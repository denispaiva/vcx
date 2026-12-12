#!/usr/bin/env python3
"""Pruebas del ciclo de hallazgos de scripts/pending_triggers.py (VCX-D087).

Sin red ni dependencias: cada caso arma un repositorio desechable con sus propias
fuentes y fija la fecha. Correr con `python3 -I scripts/tests/pending_triggers_lifecycle_test.py`.
Las pruebas del recordatorio de VCX-D058 siguen en pending-triggers.fixtures.sh.
"""
import datetime as dt
import importlib.util
import io
import json
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "pending_triggers.py"
spec = importlib.util.spec_from_file_location("pending_triggers", SCRIPT)
pt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pt)

D = dt.date.fromisoformat


def item(**kw):
    base = {"id": "x", "decision": "VCX-DTEST", "title": "T", "reviewAt": "2026-12-11"}
    base.update(kw)
    return base


class Repo:
    def __init__(self, items, schema=2):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "docs/decisions").mkdir(parents=True)
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        for k, v in (("user.email", "f@x.test"), ("user.name", "fx")):
            subprocess.run(["git", "config", k, v], cwd=self.root, check=True)
        self.write(items, schema)

    @property
    def index(self):
        return self.root / pt.TRIGGERS

    def decisions(self, *ids, about="t"):
        """Registro de decisiones mínimo, con las filas dadas. `about` es el texto de
        cada fila: una prórroga solo vale si la fila nombra el pendiente y la fecha."""
        rows = "".join(f"| {i} | {about} | e | f |\n" for i in ids)
        (self.root / pt.DECISIONS).write_text("| ID | Decisión | Estado | Fuente |\n|---|---|---|---|\n" + rows, encoding="utf-8")

    def write(self, items, schema=2):
        self.index.write_text(json.dumps({"schemaVersion": schema, "items": items}), encoding="utf-8")

    def read(self):
        return json.loads(self.index.read_text(encoding="utf-8"))

    def commit(self, msg="c"):
        subprocess.run(["git", "add", "-A"], cwd=self.root, check=True)
        subprocess.run(["git", "commit", "-qm", msg], cwd=self.root, check=True)

    def run(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = pt.main(["--root", str(self.root), *args])
        return code, out.getvalue() + err.getvalue()

    def close(self):
        self.tmp.cleanup()


class Dates(unittest.TestCase):
    def test_cordoba_not_utc(self):
        # 01:26 UTC del 12/12 es todavía el 11/12 en Córdoba.
        now = dt.datetime(2026, 12, 12, 1, 26, tzinfo=dt.timezone.utc)
        self.assertEqual(pt.today_cordoba(now), D("2026-12-11"))
        self.assertEqual(pt.today_cordoba(dt.datetime(2026, 12, 12, 3, 0, tzinfo=dt.timezone.utc)), D("2026-12-12"))

    def test_states(self):
        r = Repo([item(id="hoy"), item(id="ayer", reviewAt="2026-12-10"), item(id="pronto", reviewAt="2026-12-15"), item(id="lejos", reviewAt="2027-03-01")])
        code, out = r.run("--today", "2026-12-11", "--paths")
        self.assertEqual(code, 0)
        self.assertIn("VENCE HOY hoy", out)
        self.assertIn("VENCIDO   ayer", out)
        self.assertIn("PRÓXIMO   pronto", out)
        self.assertNotIn("lejos", out)
        r.close()

    def test_due_and_reminder_are_separate(self):
        # El recordatorio se movió al 20, pero el vencimiento original sigue el 10.
        r = Repo([item(reviewAt="2026-12-20", dueAt="2026-12-10")])
        code, out = r.run("--today", "2026-12-11", "--paths")
        self.assertIn("VENCIDO   x", out)
        self.assertIn("vencimiento venció el 2026-12-10", out)
        self.assertIn("recordatorio el 2026-12-20", out)
        r.close()


class Lifecycle(unittest.TestCase):
    def test_status_validation(self):
        bad = [
            item(status="pending"),
            item(status="blocked"),
            item(status="closed"),
            item(authority="A3"),
            item(severity="crítica"),
            item(dueAt="2026-12-20", extensions=[{"from": "2026-12-10", "to": "2026-12-15", "decision": "VCX-D1"}]),
            item(dueAt="2026-12-20", extensions=[{"from": "2026-12-10", "to": "2026-12-15", "decision": "VCX-D1"}, {"from": "2026-12-16", "to": "2026-12-20", "decision": "VCX-D2"}]),
            item(dueAt="2026-12-15", extensions=[{"from": "2026-12-10", "to": "2026-12-15"}]),
        ]
        for it in bad:
            r = Repo([it])
            try:
                code, out = r.run("--today", "2026-12-11", "--paths")
                self.assertEqual(code, 2, f"{it} → {out}")
            finally:
                r.close()

    def test_resolution_is_reported_apart_from_due_date(self):
        r = Repo([
            item(id="res", status="resolved", reviewAt="2026-12-10", closure="alertas corregidas"),
            item(id="blo", status="blocked", blockedBy="decisión del Owner sobre X", reviewAt="2027-01-01"),
            item(id="cer", status="closed", verification="PR 1", reviewAt="2026-12-01"),
        ])
        code, out = r.run("--today", "2026-12-11", "--paths")
        self.assertEqual(code, 0)
        self.assertIn("VENCIDO   res", out)
        self.assertIn("RESUELTO  res", out)
        self.assertIn("BLOQUEADO blo", out)
        self.assertNotIn("cer", out)  # un cierre no avisa
        r.close()

    def test_duplicate_open_fingerprint_is_invalid(self):
        r = Repo([item(id="a", fingerprint="f1"), item(id="b", fingerprint="f1")])
        self.assertEqual(r.run("--paths")[0], 2)
        r.write([item(id="a", fingerprint="f1", status="closed", verification="v"), item(id="b", fingerprint="f1")])
        self.assertEqual(r.run("--paths")[0], 0)  # cerrado y reabierto como otro id: válido
        r.close()

    def test_schema_v1_still_valid(self):
        r = Repo([item()], schema=1)
        self.assertEqual(r.run("--today", "2026-12-11", "--paths")[0], 0)
        r.close()

    def test_silent_extension_is_rejected(self):
        r = Repo([item(dueAt="2026-12-10", reviewAt="2026-12-10")])
        r.commit("base")
        r.write([item(dueAt="2026-12-24", reviewAt="2026-12-24")])
        r.commit("prórroga silenciosa")
        code, out = r.run("--range", "HEAD~1...HEAD", "--today", "2026-12-11")
        self.assertEqual(code, 2)
        self.assertIn("sin una prórroga registrada", out)
        subprocess.run(["git", "reset", "-q", "--hard", "HEAD~1"], cwd=r.root, check=True)
        # Mover solo el recordatorio no es una prórroga.
        r.write([item(dueAt="2026-12-10", reviewAt="2026-12-24")])
        r.commit("recordatorio")
        self.assertEqual(r.run("--range", "HEAD~1...HEAD", "--today", "2026-12-11")[0], 0)
        # Con la prórroga decidida y registrada, pasa.
        r.decisions("VCX-D999", "VCX-D998", about="prórroga de x hasta 2026-12-24")
        r.write([item(dueAt="2026-12-24", reviewAt="2026-12-24", extensions=[{"from": "2026-12-10", "to": "2026-12-24", "decision": "VCX-D999", "authority": "A2"}])])
        r.commit("prórroga del Owner")
        self.assertEqual(r.run("--range", "HEAD~1...HEAD", "--today", "2026-12-11")[0], 0)
        # Reescribir una prórroga anterior no.
        r.write([item(dueAt="2026-12-24", reviewAt="2026-12-24", extensions=[{"from": "2026-12-10", "to": "2026-12-24", "decision": "VCX-D998", "authority": "A2"}])])
        r.commit("reescritura")
        code, out = r.run("--range", "HEAD~1...HEAD")
        self.assertEqual(code, 2)
        self.assertIn("se reescribió una prórroga", out)
        r.close()


class History(unittest.TestCase):
    """H5, revisión de Codex del 2026-12-11: integridad histórica en --range."""

    def setUp(self):
        self.r = Repo([item(id="a", dueAt="2026-12-10", reviewAt="2026-12-10"), item(id="b", dueAt="2026-12-10", reviewAt="2026-12-10")])
        self.r.decisions("VCX-D058", "VCX-D099", about="prórrogas de a y c hasta 2026-12-24, 2027-01-15 y 2027-01-30")
        self.r.commit("base")

    def tearDown(self):
        self.r.close()

    def ext(self, frm, to, decision="VCX-D099", **kw):
        return {"from": frm, "to": to, "decision": decision, "authority": "A2", **kw}

    def check(self, items, expect=None):
        self.r.write(items)
        self.r.commit("cambio")
        code, out = self.r.run("--range", "HEAD~1...HEAD", "--today", "2026-12-11")
        subprocess.run(["git", "reset", "-q", "--hard", "HEAD~1"], cwd=self.r.root, check=True)
        if expect is None:
            self.assertEqual(code, 0, out)
        else:
            self.assertEqual(code, 2, out)
            self.assertIn(expect, out)

    def test_codex_counterexample(self):
        # El contraejemplo reproducido: se borra b y la primera prórroga de a no parte de su vencimiento.
        self.check([item(id="a", dueAt="2027-01-30", reviewAt="2027-01-30", extensions=[self.ext("2027-01-01", "2027-01-30")])], "b: desapareció")
        self.check([item(id="a", dueAt="2027-01-30", reviewAt="2027-01-30", extensions=[self.ext("2027-01-01", "2027-01-30")]), item(id="b", dueAt="2026-12-10", reviewAt="2026-12-10")],
                   "parte de 2027-01-01, pero el vencimiento efectivo anterior era 2026-12-10")

    def test_valid_extension_and_closure(self):
        b = item(id="b", dueAt="2026-12-10", reviewAt="2026-12-10")
        self.check([item(id="a", dueAt="2026-12-24", reviewAt="2026-12-24", extensions=[self.ext("2026-12-10", "2026-12-24")]), b])
        # Cerrar en vez de borrar sí.
        self.check([item(id="a", dueAt="2026-12-10", reviewAt="2026-12-10", status="closed", verification="v"), b])

    def test_decision_reference_and_authority(self):
        b = item(id="b", dueAt="2026-12-10", reviewAt="2026-12-10")
        mk = lambda e: [item(id="a", dueAt="2026-12-24", reviewAt="2026-12-24", extensions=[e]), b]
        self.check(mk({"from": "2026-12-10", "to": "2026-12-24", "decision": "el Owner dijo que sí", "authority": "A2"}), "no texto libre")
        self.check(mk(self.ext("2026-12-10", "2026-12-24", decision="VCX-D777")), "cita VCX-D777, que no está en")
        self.check(mk({"from": "2026-12-10", "to": "2026-12-24", "decision": "VCX-D099", "authority": "A1"}), "authority A2")
        self.check(mk(self.ext("2026-12-10", "2026-12-10")), "`to` tiene que ser posterior")

    def test_chain_and_closed_entries(self):
        b = item(id="b", dueAt="2026-12-10", reviewAt="2026-12-10")
        e1 = self.ext("2026-12-10", "2026-12-24")
        self.r.write([item(id="a", dueAt="2026-12-24", reviewAt="2026-12-24", extensions=[e1]), b])
        self.r.commit("primera prórroga")
        # Segunda prórroga que no continúa la primera: rechazada por el índice mismo.
        self.check([item(id="a", dueAt="2027-01-15", reviewAt="2027-01-15", extensions=[e1, self.ext("2026-12-30", "2027-01-15")]), b], "no continúa la prórroga anterior")
        # Un pendiente nuevo no trae prórrogas.
        self.check([item(id="a", dueAt="2026-12-24", reviewAt="2026-12-24", extensions=[e1]), b, item(id="c", dueAt="2027-01-15", reviewAt="2027-01-15", extensions=[self.ext("2026-12-30", "2027-01-15")])], "un pendiente nuevo no trae prórrogas")
        # Un cerrado no se reabre sin evento.
        self.r.write([item(id="a", dueAt="2026-12-24", reviewAt="2026-12-24", extensions=[e1]), item(id="b", dueAt="2026-12-10", reviewAt="2026-12-10", status="closed", verification="v")])
        self.r.commit("cierre")
        self.check([item(id="a", dueAt="2026-12-24", reviewAt="2026-12-24", extensions=[e1]), b], "se reabrió sin un evento")
        self.check([item(id="a", dueAt="2026-12-24", reviewAt="2026-12-24", extensions=[e1])], "b: desapareció")

    def test_schema_v1_migration(self):
        r = Repo([item(id="a", reviewAt="2026-12-10")], schema=1)
        r.commit("v1")
        r.write([item(id="a", reviewAt="2026-12-10", dueAt="2026-12-10")])
        r.commit("migración")
        self.assertEqual(r.run("--range", "HEAD~1...HEAD", "--today", "2026-12-11")[0], 0)
        r.write([item(id="a", reviewAt="2026-12-30", dueAt="2026-12-30")])
        r.commit("migración que corre la fecha")
        code, out = r.run("--range", "HEAD~1...HEAD")
        self.assertEqual(code, 2)
        self.assertIn("sin una prórroga registrada", out)
        r.close()


class DigestOverTime(unittest.TestCase):
    """H6, revisión de Codex del 2026-12-11: el tiempo cambia el estado sin tocar el archivo."""

    def setUp(self):
        self.base = item(id="d", reviewAt="2026-12-12", dueAt="2026-12-12", authority="A2", severity="media")

    def run_digest(self, items, today, seen):
        loaded = [pt.validate_item(i, i["id"]) for i in items]
        return pt.digest(loaded, D(today), 14, seen)

    def mark(self, items, today):
        lines, snap = self.run_digest(items, today, None)
        return {"today": today, "markedAt": today, "snapshot": snap}

    def test_due_today_then_overdue(self):
        seen = self.mark([self.base], "2026-12-11")  # próximo
        lines, snap = self.run_digest([self.base], "2026-12-12", seen)
        self.assertIn("Decisiones del Owner:", lines)
        self.assertTrue(any("vence hoy" in l for l in lines), lines)
        seen = {"markedAt": "2026-12-12", "snapshot": snap}
        lines, snap = self.run_digest([self.base], "2026-12-12", seen)
        self.assertEqual(lines, ["Crianza: sin novedades desde 2026-12-12."])  # consulta repetida
        lines, snap = self.run_digest([self.base], "2026-12-13", seen)
        self.assertTrue(any("vencido" in l for l in lines), lines)  # vence hoy -> vencido
        seen = {"markedAt": "2026-12-13", "snapshot": snap}
        self.assertEqual(self.run_digest([self.base], "2026-12-14", seen)[0], ["Crianza: sin novedades desde 2026-12-13."])  # sigue vencido: no se repite

    def test_field_changes_are_news(self):
        overdue = dict(self.base, reviewAt="2026-12-01", dueAt="2026-12-01")
        seen = self.mark([overdue], "2026-12-11")
        cases = {
            "severidad": dict(overdue, severity="alta"),
            "autoridad": dict(overdue, authority="A1"),
            "recomendación": dict(overdue, action="hacer otra cosa"),
            "bloqueo": dict(overdue, status="blocked", blockedBy="otro"),
            "evidencia": dict(overdue, evidenceRevision="r2"),
            "resolución": dict(overdue, status="resolved", closure="hecho"),
        }
        for name, changed in cases.items():
            lines, _ = self.run_digest([changed], "2026-12-11", seen)
            self.assertNotIn("Crianza: sin novedades desde 2026-12-11.", lines, name)
        closed = dict(overdue, status="closed", verification="v", history=[{"at": "2026-12-11", "event": "cerrado"}])
        lines, _ = self.run_digest([closed], "2026-12-11", seen)
        self.assertIn("  - d: cerrado el 2026-12-11", lines)

    def test_day_change_in_cordoba(self):
        # 02:30 UTC del 12/12 es todavía 11/12 en Córdoba: el pendiente no vence hoy.
        now = dt.datetime(2026, 12, 12, 2, 30, tzinfo=dt.timezone.utc)
        today = pt.today_cordoba(now)
        self.assertEqual(str(today), "2026-12-11")
        seen = self.mark([self.base], str(today))
        self.assertEqual(self.run_digest([self.base], str(pt.today_cordoba(now)), seen)[0], ["Crianza: sin novedades desde 2026-12-11."])
        later = pt.today_cordoba(dt.datetime(2026, 12, 12, 3, 30, tzinfo=dt.timezone.utc))
        self.assertTrue(any("vence hoy" in l for l in self.run_digest([self.base], str(later), seen)[0]))


class Record(unittest.TestCase):
    def setUp(self):
        self.r = Repo([item(id="viejo")])
        self.f = self.r.root / "hallazgo.json"

    def tearDown(self):
        self.r.close()

    def rec(self, finding, today="2026-12-11"):
        self.f.write_text(json.dumps(finding), encoding="utf-8")
        return self.r.run("--record", str(self.f), "--today", today)

    def finding(self, **kw):
        base = {"id": "mw-openai", "decision": "VCX-D087", "title": "model-watch falla con OpenAI", "fingerprint": "model-watch:openai:estructura",
                "evidenceRevision": "run-47962168538", "owner": "solera", "authority": "A0", "severity": "media", "reviewAt": "2026-12-15"}
        base.update(kw)
        return base

    def test_record_is_idempotent(self):
        self.assertEqual(self.rec(self.finding()), (0, "registrado: mw-openai\n"))
        before = self.r.index.read_bytes()
        self.assertEqual(self.rec(self.finding()), (0, "ya registrado: mw-openai\n"))
        self.assertEqual(self.r.index.read_bytes(), before)  # repetir no escribe
        saved = self.r.read()["items"][-1]
        self.assertEqual(saved["detectedAt"], "2026-12-11")
        self.assertEqual(saved["status"], "open")

    def test_reopen_only_with_new_evidence(self):
        self.rec(self.finding())
        data = self.r.read()
        data["items"][-1].update(status="closed", verification="PR de la corrección")
        self.r.index.write_text(json.dumps(data), encoding="utf-8")
        self.assertEqual(self.rec(self.finding())[1], "cerrado, misma evidencia: mw-openai\n")
        self.assertEqual(self.r.read()["items"][-1]["status"], "closed")
        code, out = self.rec(self.finding(evidenceRevision="run-50000000000", evidence="nueva corrida en rojo"), today="2026-12-14")
        self.assertEqual(out, "reabierto: mw-openai\n")
        saved = self.r.read()["items"][-1]
        self.assertEqual(saved["status"], "open")
        self.assertEqual(saved["history"], [{"at": "2026-12-14", "event": "reabierto", "evidence": "nueva corrida en rojo"}])
        self.assertEqual(saved["detectedAt"], "2026-12-11")  # la fecha original se conserva

    def test_record_rejects_incomplete_findings(self):
        self.assertEqual(self.rec(self.finding(fingerprint=""))[0], 2)
        self.assertEqual(self.rec(self.finding(authority="A1"))[0], 2)  # A1 sin autorización vigente
        self.assertEqual(self.rec(self.finding(id="viejo"))[0], 2)  # id de otro pendiente
        self.assertEqual(self.rec(self.finding(status="closed"))[0], 2)  # cerrar sin verificación
        self.assertEqual(len(self.r.read()["items"]), 1)

    def test_partial_write_leaves_index_intact(self):
        before = self.r.index.read_bytes()
        with self.assertRaises(TypeError):
            pt.write_atomic(self.r.index, {"no serializable": object()})
        self.assertEqual(self.r.index.read_bytes(), before)
        self.assertEqual([p.name for p in self.r.index.parent.iterdir()], ["pending-triggers.json"])


class Digest(unittest.TestCase):
    def test_digest_shows_news_once(self):
        r = Repo([
            item(id="dec", authority="A2", reviewAt="2026-12-09", action="decidir X"),
            item(id="riesgo", severity="alta", reviewAt="2027-01-01"),
            item(id="blo", status="blocked", blockedBy="Y", reviewAt="2027-01-01"),
            item(id="lejos", reviewAt="2027-06-01"),
        ])
        state = r.root / "estado" / "digest.json"
        code, out = r.run("--digest", "--today", "2026-12-11", "--state", str(state), "--mark-seen")
        self.assertEqual(code, 0)
        self.assertIn("Decisiones del Owner:\n  - dec (abierto · vencido; VCX-DTEST): T. Recomendación: decidir X", out)
        self.assertIn("Riesgos importantes:\n  - riesgo", out)
        self.assertIn("Bloqueos:\n  - blo", out)
        self.assertNotIn("lejos", out)
        code, out = r.run("--digest", "--today", "2026-12-11", "--state", str(state))
        self.assertEqual(out.strip(), "Crianza: sin novedades desde 2026-12-11.")
        # Un cambio muestra solo lo cambiado, y la acción registrada.
        data = r.read()
        data["items"][0].update(status="resolved", history=[{"at": "2026-12-12", "event": "resuelto", "evidence": "PR 9"}])
        r.index.write_text(json.dumps(data), encoding="utf-8")
        code, out = r.run("--digest", "--today", "2026-12-11", "--state", str(state))
        self.assertIn("dec (resuelto, pendiente de verificación · vencido", out)
        self.assertNotIn("riesgo", out)
        self.assertIn("dec: resuelto el 2026-12-12 (PR 9)", out)
        # Una marca ilegible no silencia: muestra el resumen completo.
        state.write_text("{roto", encoding="utf-8")
        self.assertIn("riesgo", r.run("--digest", "--today", "2026-12-11", "--state", str(state))[1])
        r.close()

    def test_digest_without_state_is_read_only(self):
        r = Repo([item(id="dec", authority="A2", reviewAt="2026-12-09")])
        before = r.index.read_bytes()
        r.run("--digest", "--today", "2026-12-11", "--mark-seen")  # sin --state no hay dónde marcar
        self.assertEqual(r.index.read_bytes(), before)
        self.assertEqual(sorted(p.name for p in r.root.iterdir()), [".git", "docs"])
        r.close()


class SecondCycle(unittest.TestCase):
    """Segundo ciclo de revisión de Codex del 2026-12-11 (A3, A4, M4). Familias de
    casos, no solo los contraejemplos informados."""

    # A3: el vencimiento efectivo no se borra ni se mueve sin una prórroga nueva.
    def test_due_date_cannot_vanish_or_move(self):
        shift = lambda d, n: str(D(d) + dt.timedelta(days=n))
        for due, review in (("2026-12-10", "2026-12-10"), ("2026-12-20", "2026-12-12")):
            r = Repo([item(id="a", dueAt=due, reviewAt=review, history=[{"event": "detected", "at": "2026-12-01"}])])
            r.decisions("VCX-D099", about="t")
            r.commit("base")
            h = [{"event": "detected", "at": "2026-12-01"}]
            bad = {
                "quitar dueAt": item(id="a", reviewAt=review, history=h),
                "quitar dueAt y correr reviewAt un año": item(id="a", reviewAt=shift(review, 365), history=h),
                "quitar dueAt y correr reviewAt un día": item(id="a", reviewAt=shift(review, 1), history=h),
                "dueAt vacío": item(id="a", dueAt="", reviewAt=review, history=h),
                "adelantar dueAt": item(id="a", dueAt=shift(due, -1), reviewAt=shift(due, -1), history=h),
                "atrasar dueAt": item(id="a", dueAt=shift(due, 30), reviewAt=review, history=h),
                "quitar un evento de history": item(id="a", dueAt=due, reviewAt=review, history=[]),
                "editar un evento de history": item(id="a", dueAt=due, reviewAt=review, history=[{"event": "detected", "at": "2026-11-01"}]),
                "quitar history": item(id="a", dueAt=due, reviewAt=review),
            }
            good = {
                "correr solo el recordatorio": item(id="a", dueAt=due, reviewAt=shift(review, 3), history=h),
                "agregar un evento": item(id="a", dueAt=due, reviewAt=review, history=h + [{"event": "triaged", "at": "2026-12-11"}]),
            }
            for name, it in {**bad, **good}.items():
                with self.subTest(due=due, review=review, case=name):
                    r.write([it])
                    r.commit(name)
                    code, out = r.run("--range", "HEAD~1...HEAD", "--today", "2026-12-11")
                    subprocess.run(["git", "reset", "-q", "--hard", "HEAD~1"], cwd=r.root, check=True)
                    self.assertEqual(code, 2 if name in bad else 0, out)
            r.close()

    # A4: sin registro no hay prórroga válida, y la decisión tiene que nombrarla.
    def test_extension_needs_a_registry_row_that_names_it(self):
        ext = {"from": "2026-12-10", "to": "2026-12-24", "decision": "VCX-D099", "authority": "A2"}
        it = item(id="sec-1", dueAt="2026-12-24", reviewAt="2026-12-24", extensions=[ext])
        with self.assertRaisesRegex(pt.DataError, "sin el registro, la autoridad de una prórroga no se verifica"):
            pt.validate_item(it, "w", None)
        pt.validate_item(item(id="sec-1", dueAt="2026-12-10"), "w", None)  # sin prórrogas, sin registro: válido
        rows = {
            "prórroga de sec-1 hasta 2026-12-24": True,
            "prórroga de sec-1": False,
            "hasta 2026-12-24": False,
            "prórroga de sec-10 hasta 2026-12-24": False,
            "prórroga de xsec-1 hasta 2026-12-24": False,
            "prórroga de sec-1 hasta 2026-12-25": False,
            "otra cosa": False,
        }
        for text, ok in rows.items():
            with self.subTest(row=text):
                decisions = {"VCX-D099": f"| VCX-D099 | {text} | e | f |"}
                if ok:
                    pt.validate_item(it, "w", decisions)
                else:
                    with self.assertRaisesRegex(pt.DataError, "no acredita esta prórroga"):
                        pt.validate_item(it, "w", decisions)
        # Por CLI: un repositorio sin registro falla con diagnóstico, no en silencio.
        r = Repo([it])
        code, out = r.run("--today", "2026-12-11")
        self.assertEqual(code, 2, out)
        self.assertIn("no se puede leer docs/decisions/README.md", out)
        r.close()

    # M4: cada fecha tiene su propio estado; un cambio en cualquiera es novedad.
    def test_each_date_state_is_news(self):
        start = D("2026-12-01")
        cases = 0
        for r_off in range(0, 6):
            for d_off in range(r_off + 1, 8):
                review, due = start + dt.timedelta(days=r_off), start + dt.timedelta(days=d_off)
                it = pt.validate_item(item(id="m", reviewAt=str(review), dueAt=str(due), authority="A2"), "m")
                for n in range(0, 9):
                    today = start + dt.timedelta(days=n)
                    before = [pt.date_state(d, today, 2)[0] for d in (review, due)]
                    after = [pt.date_state(d, today + dt.timedelta(days=1), 2)[0] for d in (review, due)]
                    _, snap = pt.digest([it], today, 2, None)
                    lines, _ = pt.digest([it], today + dt.timedelta(days=1), 2, {"markedAt": str(today), "snapshot": snap})
                    quiet = lines == [f"Crianza: sin novedades desde {today}."]
                    with self.subTest(review=str(review), due=str(due), today=str(today)):
                        self.assertEqual(quiet, before == after, lines)
                        if after[1] in ("vencido", "vence hoy") and before[1] != after[1]:
                            self.assertTrue(any(f"vencimiento {after[1]}" in l for l in lines), lines)
                    cases += 1
        self.assertGreater(cases, 150)

    def test_codex_m4_counterexample(self):
        # Recordatorio ya vencido; el vencimiento llega hoy: el resumen lo informa.
        it = pt.validate_item(item(id="m", reviewAt="2026-12-05", dueAt="2026-12-12", authority="A2"), "m")
        _, snap = pt.digest([it], D("2026-12-11"), 14, None)
        lines, _ = pt.digest([it], D("2026-12-12"), 14, {"markedAt": "2026-12-11", "snapshot": snap})
        self.assertTrue(any("recordatorio vencido · vencimiento vence hoy" in l for l in lines), lines)


if __name__ == "__main__":
    result = unittest.main(exit=False, verbosity=1).result
    sys.exit(0 if result.wasSuccessful() else 1)
