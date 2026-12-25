#!/usr/bin/env python3
"""Pruebas del ciclo de hallazgos de scripts/pending_triggers.py (VCX-D087).

Sin red ni dependencias: cada caso arma un repositorio desechable con sus propias
fuentes y fija la fecha. Correr con `python3 -I scripts/tests/pending_triggers_lifecycle_test.py`.
Las pruebas del recordatorio de VCX-D058 siguen en pending-triggers.fixtures.sh.
"""
import datetime as dt
import importlib.util
import io
import itertools
import json
import random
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
        return {"snapshotVersion": 2, "today": today, "markedAt": today, "snapshot": snap}

    def test_due_today_then_overdue(self):
        seen = self.mark([self.base], "2026-12-11")  # próximo
        lines, snap = self.run_digest([self.base], "2026-12-12", seen)
        self.assertIn("Decisiones del Owner:", lines)
        self.assertTrue(any("vence hoy" in l for l in lines), lines)
        seen = {"snapshotVersion": 2, "markedAt": "2026-12-12", "snapshot": snap}
        lines, snap = self.run_digest([self.base], "2026-12-12", seen)
        self.assertEqual(lines, ["Crianza: sin novedades desde 2026-12-12."])  # consulta repetida
        lines, snap = self.run_digest([self.base], "2026-12-13", seen)
        self.assertTrue(any("vencido" in l for l in lines), lines)  # vence hoy -> vencido
        seen = {"snapshotVersion": 2, "markedAt": "2026-12-13", "snapshot": snap}
        self.assertEqual(self.run_digest([self.base], "2026-12-14", seen)[0], ["Crianza: sin novedades desde 2026-12-13."])  # sigue vencido: no se repite

    def test_field_changes_are_news(self):
        overdue = dict(self.base, reviewAt="2026-12-01", dueAt="2026-12-01")
        seen = self.mark([overdue], "2026-12-11")
        cases = {
            "severidad": dict(overdue, severity="alta"),
            "autoridad": dict(overdue, authority="A1", authorization="decisión vigente"),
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
        self.assertIn("Cierres verificados:", lines)
        self.assertTrue(any(l.startswith("  - d (cerrado;") and "evento «cerrado» el 2026-12-11" in l for l in lines), lines)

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
        self.assertEqual(self.rec(self.finding(status="closed"))[0], 2)  # el productor no controla el ciclo de vida
        self.assertEqual(len(self.r.read()["items"]), 1)

    def test_partial_write_leaves_index_intact(self):
        before = self.r.index.read_bytes()
        with self.assertRaises(TypeError):
            pt.write_atomic(self.r.index, {"no serializable": object()})
        self.assertEqual(self.r.index.read_bytes(), before)
        self.assertEqual([p.name for p in self.r.index.parent.iterdir()], ["pending-triggers.json"])


class Cycle4(unittest.TestCase):
    def record(self, repo, finding, today="2026-12-12"):
        source = repo.root / "finding.json"
        source.write_text(json.dumps(finding), encoding="utf-8")
        return repo.run("--record", str(source), "--today", today)

    def finding(self, **over):
        value = {
            "id": "cycle-4",
            "decision": "VCX-D087",
            "title": "hallazgo del ciclo 4",
            "fingerprint": "cycle-4:fingerprint",
            "evidenceRevision": "r2",
            "owner": "solera",
            "authority": "A0",
            "severity": "alta",
            "reviewAt": "2026-12-20",
        }
        value.update(over)
        return value

    def test_n24_n36_creation_rejects_a_producer_claiming_closed(self):
        repo = Repo([])
        try:
            code, out = self.record(repo, self.finding(status="closed", verification="no verificada"))
            self.assertEqual(code, 2, out)
            self.assertEqual(repo.read()["items"], [])
        finally:
            repo.close()

    def test_n25_n26_n28_reject_non_text_contract_fields(self):
        for value in (None, {}, [], False):
            with self.subTest(field="authorization", value=value):
                repo = Repo([])
                try:
                    code, _ = self.record(repo, self.finding(authority="A1", authorization=value))
                    self.assertEqual(code, 2)
                    self.assertEqual(repo.read()["items"], [])
                finally:
                    repo.close()
            with self.subTest(field="verification", value=value):
                with self.assertRaises(pt.DataError):
                    pt.validate_item(item(status="closed", verification=value), "closed")
        for value in ({}, [], False, 7):
            with self.subTest(field="fingerprint", value=value):
                repo = Repo([])
                try:
                    code, _ = self.record(repo, self.finding(fingerprint=value))
                    self.assertEqual(code, 2)
                    self.assertEqual(repo.read()["items"], [])
                finally:
                    repo.close()

    def test_n27_record_rejects_transition_that_range_would_reject(self):
        closed = item(
            id="cycle-4",
            fingerprint="cycle-4:fingerprint",
            status="closed",
            verification="verified-v1",
            evidenceRevision="r1",
            history=[{"at": "2026-12-10", "event": "cerrado", "evidence": "verified-v1"}],
        )
        repo = Repo([closed])
        try:
            before = repo.index.read_bytes()
            code, out = self.record(repo, self.finding(evidence=" verified-v1 "))
            self.assertEqual(code, 2, out)
            self.assertEqual(repo.index.read_bytes(), before)
        finally:
            repo.close()

    def test_n30_dates_require_the_complete_iso_value(self):
        self.assertEqual(pt.parse_date("2027-01-18T00:00:00Z", "event"), D("2027-01-18"))
        for value in ("2027-01-18oops", "2027-01-18T00:00:00Zoops", 20270118):
            with self.subTest(value=value), self.assertRaises(pt.DataError):
                pt.parse_date(value, "event")

    def test_n31_reopening_normalizes_text_and_rejects_non_text_revisions(self):
        closed = item(
            id="cycle-4",
            fingerprint="cycle-4:fingerprint",
            status="closed",
            verification="verified-v1",
            evidenceRevision="r1",
            history=[{"at": "2026-12-10", "event": "cerrado", "evidence": "e1"}],
        )
        for revision in ({}, [], False):
            repo = Repo([closed])
            try:
                code, _ = self.record(repo, self.finding(evidenceRevision=revision, evidence="e2"))
                self.assertEqual(code, 2)
                self.assertEqual(repo.read()["items"][0]["status"], "closed")
            finally:
                repo.close()
        repo = Repo([closed])
        try:
            code, out = self.record(repo, self.finding(evidenceRevision=" r1 ", evidence="e2"))
            self.assertEqual(code, 0, out)
            self.assertIn("misma evidencia", out)
            self.assertEqual(repo.read()["items"][0]["status"], "closed")
        finally:
            repo.close()

    def test_n29_digest_tracks_responsible_and_human_decision_status(self):
        today = D("2026-12-12")
        before = pt.validate_item(item(id="owner", responsible="alice"), "owner")
        _, snap = pt.digest([before], today, 14)
        seen = {"snapshotVersion": 2, "markedAt": str(today), "snapshot": snap}
        after = pt.validate_item(item(id="owner", responsible="bob"), "owner")
        lines, _ = pt.digest([after], today, 14, seen)
        self.assertTrue(any("responsable: alice → bob" in line for line in lines), lines)

        repo = Repo([])
        try:
            evaluations = repo.root / pt.EVALUATIONS
            evaluations.mkdir(parents=True)
            path = evaluations / "candidate.evaluation.json"
            evaluation = {
                "candidate": {"id": "candidate"},
                "humanDecision": {"status": "deferred", "reviewAt": "2026-12-20"},
            }
            path.write_text(json.dumps(evaluation), encoding="utf-8")
            initial = pt.load_items(pt.Tree(repo.root))
            _, snap = pt.digest(initial, today, 14)
            evaluation["humanDecision"]["status"] = "rejected"
            path.write_text(json.dumps(evaluation), encoding="utf-8")
            changed = pt.load_items(pt.Tree(repo.root))
            lines, _ = pt.digest(changed, today, 14, {"snapshotVersion": 2, "markedAt": str(today), "snapshot": snap})
            self.assertTrue(any("decisión humana: deferred → rejected" in line for line in lines), lines)
        finally:
            repo.close()


class Cycle5(unittest.TestCase):
    def record(self, repo, finding, today="2026-12-12"):
        source = repo.root / "finding.json"
        source.write_text(json.dumps(finding), encoding="utf-8")
        return repo.run("--record", str(source), "--today", today)

    def finding(self, **over):
        value = {
            "id": "cycle-5",
            "decision": "VCX-D087",
            "title": "hallazgo del ciclo 5",
            "fingerprint": "cycle-5:fingerprint",
            "evidenceRevision": "r2",
            "owner": "solera",
            "authority": "A0",
            "severity": "media",
            "reviewAt": "2026-12-20",
        }
        value.update(over)
        return value

    def test_n29_digest_tracks_all_owner_relevant_fields_without_echoing_long_values(self):
        today = D("2026-12-12")
        base = item(id="digest", authority="A1", authorization="auth-1", origin="source-1", paths=["a/**"])
        before = pt.validate_item(base, "digest")
        _, snap = pt.digest([before], today, 14)
        cases = {
            "title": ("otro título secreto", "título actualizado"),
            "origin": ("otro origen secreto", "origen actualizado"),
            "authorization": ("auth-2-secreta", "autorización actualizada"),
            "paths": (["b/**"], "rutas actualizadas"),
            "decision": ("VCX-D999-secreta", "decisión actualizada"),
        }
        for field, (value, message) in cases.items():
            with self.subTest(field=field):
                changed = dict(base, **{field: value})
                lines, _ = pt.digest([pt.validate_item(changed, "digest")], today, 14,
                                     {"snapshotVersion": 2, "markedAt": str(today), "snapshot": snap})
                text = "\n".join(lines)
                self.assertIn(message, text)
                if field not in ("title", "decision"):  # título y referencia se muestran siempre como identidad del ítem
                    self.assertNotIn(str(value), text)

    def test_n29_old_digest_marks_are_recognized_without_spurious_field_changes(self):
        today = D("2026-12-12")
        current = pt.validate_item(item(id="legacy", origin="source", paths=["a/**"]), "legacy")
        _, snap = pt.digest([current], today, 14)
        old = json.loads(json.dumps(snap))
        for field in ("title", "origin", "authorization", "paths", "decision"):
            old["legacy"].pop(field, None)
        lines, _ = pt.digest([current], today, 14, {"markedAt": str(today), "snapshot": old})
        text = "\n".join(lines)
        self.assertIn("marca anterior usa un esquema previo", text)
        self.assertNotIn("actualizad", text)

    def test_n38_v2_digest_marks_with_tooling_evaluations_are_not_legacy(self):
        today = D("2026-12-12")
        current = pt.validate_item(item(id="digest-v2"), "digest-v2")
        evaluation = {
            "id": "tooling:example", "ref": "docs/tooling/evaluations/example.evaluation.json",
            "title": "evaluación de example (accepted)", "paths": [],
            "dates": [("revisión", D("2026-12-20"))], "status": "open",
            "raw": {"humanDecisionStatus": "accepted"}, "indexed": False,
        }
        _, snap = pt.digest([current, evaluation], today, 14)
        mark = {"snapshotVersion": 2, "markedAt": str(today), "snapshot": snap}

        lines, _ = pt.digest([current, evaluation], today, 14, mark)
        self.assertEqual(lines, [f"Crianza: sin novedades desde {today}."])

        changed = pt.validate_item(item(id="digest-v2", severity="alta"), "digest-v2")
        lines, _ = pt.digest([changed, evaluation], today, 14, mark)
        text = "\n".join(lines)
        self.assertIn("severidad: — → alta", text)
        self.assertNotIn("esquema previo", text)

    def test_n31_range_normalizes_both_evidence_revisions(self):
        closed = item(
            id="x", status="closed", verification="v1", evidenceRevision="r1",
            history=[{"at": "2026-12-10", "event": "cerrado", "evidence": "e1"}],
        )
        reopened = item(
            id="x", status="open", evidenceRevision=" r1 ",
            history=closed["history"] + [{"at": "2026-12-12", "event": "reabierto", "evidence": "e2"}],
        )
        problems = pt.transition_problems({"x": closed}, [pt.validate_item(reopened, "x")])
        self.assertTrue(any("sin una revisión de evidencia nueva" in p for p in problems), problems)

    def test_n35_record_prefers_the_open_match_and_validates_the_whole_index(self):
        closed = item(id="closed", fingerprint="same", status="closed", verification="v1", evidenceRevision="r1")
        opened = item(id="open", fingerprint="same")
        repo = Repo([closed, opened])
        try:
            before = repo.index.read_bytes()
            code, out = self.record(repo, self.finding(fingerprint=" same ", evidenceRevision="r2", evidence="e2"))
            self.assertEqual(code, 0, out)
            self.assertEqual(out, "ya registrado: open\n")
            self.assertEqual(repo.index.read_bytes(), before)
        finally:
            repo.close()

        invalid = Repo([item(id="a", fingerprint="same"), item(id="b", fingerprint=" same ")])
        try:
            before = invalid.index.read_bytes()
            code, out = self.record(invalid, self.finding(fingerprint="same"))
            self.assertEqual(code, 2, out)
            self.assertIn("huella repetida", out)
            self.assertEqual(invalid.index.read_bytes(), before)
        finally:
            invalid.close()

    def test_n36_record_preserves_origin_and_closure_and_rejects_lifecycle_fields(self):
        repo = Repo([])
        try:
            code, out = self.record(repo, self.finding(origin="model-watch", closure="corrida verde"))
            self.assertEqual(code, 0, out)
            saved = repo.read()["items"][0]
            self.assertEqual(saved["origin"], "model-watch")
            self.assertEqual(saved["closure"], "corrida verde")
        finally:
            repo.close()

        forbidden = {"status": "closed", "verification": "v", "history": [], "extensions": [], "blockedBy": "x"}
        for field, value in forbidden.items():
            with self.subTest(field=field):
                repo = Repo([])
                try:
                    code, out = self.record(repo, self.finding(**{field: value}))
                    self.assertEqual(code, 2, out)
                    self.assertIn(field, out)
                    self.assertEqual(repo.read()["items"], [])
                finally:
                    repo.close()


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
        self.assertEqual(json.loads(state.read_text(encoding="utf-8"))["snapshotVersion"], 2)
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
        self.assertIn("evento «resuelto» el 2026-12-12 (PR 9)", out)
        self.assertEqual(out.count("  - dec ("), 1)  # el ítem y su evento, una sola vez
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
                    lines, _ = pt.digest([it], today + dt.timedelta(days=1), 2, {"snapshotVersion": 2, "markedAt": str(today), "snapshot": snap})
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
        lines, _ = pt.digest([it], D("2026-12-12"), 14, {"snapshotVersion": 2, "markedAt": "2026-12-11", "snapshot": snap})
        self.assertTrue(any("recordatorio vencido · vencimiento vence hoy" in l for l in lines), lines)


def sh(root, *args):
    return subprocess.run(["git", *args], cwd=root, check=True, capture_output=True, text=True).stdout.strip()


class ThirdCycle(unittest.TestCase):
    """Tercer ciclo (revisión de Codex del 2026-12-12): N04, N05, N06 y N14. Invariantes
    sobre familias generadas de entradas, no solo los contraejemplos informados."""

    E0 = {"at": "2026-12-01", "event": "detectado", "evidence": "e0"}

    def ext(self, frm, to, decision="VCX-D099"):
        return {"from": frm, "to": to, "decision": decision, "authority": "A2"}

    # N04: el veredicto de un rango explícito depende solo de sus objetos.
    def test_range_verdict_does_not_depend_on_checkout(self):
        a = item(id="a", dueAt="2026-12-10", reviewAt="2026-12-10", paths=["src/**"])
        b = item(id="b", dueAt="2026-12-10", reviewAt="2026-12-10", status="closed", verification="v1",
                 evidenceRevision="r1", history=[self.E0])
        r = Repo([a, b])
        r.decisions("VCX-D099", about="prórroga de a hasta 2026-12-24")
        r.commit("base")
        root = r.root
        base = sh(root, "rev-parse", "HEAD")
        sh(root, "branch", "-M", "main")
        commits = {"base": base}

        def branch(name, start, steps):
            sh(root, "checkout", "-q", "-B", name, start)
            for label, items in steps:
                r.write(items)
                (root / "src").mkdir(exist_ok=True)
                (root / "src" / f"{label}.txt").write_text(label, encoding="utf-8")
                r.commit(label)
                commits[label] = sh(root, "rev-parse", "HEAD")

        a_ext = item(id="a", dueAt="2026-12-24", reviewAt="2026-12-24", paths=["src/**"], extensions=[self.ext("2026-12-10", "2026-12-24")])
        b_open = dict(b, status="open")
        branch("borra", base, [("borra", [a])])                                         # N04: b desaparece
        branch("prorroga", base, [("prorroga", [a_ext, b])])                            # válida
        branch("reabre", base, [("reabre", [a, dict(b_open, history=[self.E0, {}])])])  # N05: evento vacío
        branch("reabre-bien", base, [("reabre-bien", [a, dict(b_open, evidenceRevision="r2", history=[self.E0, {"at": "2026-12-11", "event": "reabierto", "evidence": "e1"}])])])
        # main avanza: borra el registro de decisiones (sin registro no hay autoridad en ese checkout).
        sh(root, "checkout", "-q", "main")
        (root / pt.DECISIONS).unlink()
        r.commit("main sin registro")
        commits["main"] = sh(root, "rev-parse", "HEAD")
        # El commit de integración que generaría GitHub para el PR «prorroga».
        sh(root, "checkout", "-q", "--detach", "main")
        sh(root, "merge", "-q", "--no-edit", "prorroga")
        commits["merge"] = sh(root, "rev-parse", "HEAD")

        expected = {"borra": 2, "prorroga": 0, "reabre": 2, "reabre-bien": 0}
        ranges = [(f"{commits['base']}...{commits[k]}", code) for k, code in expected.items()]
        ranges += [(f"{commits['main']}...{commits[k]}", code) for k, code in expected.items()]  # base común = base
        ranges += [(f"{commits['base']}..{commits[k]}", code) for k, code in expected.items()]

        def dirty(kind):
            if kind == "índice roto":
                r.index.write_text("{", encoding="utf-8")
            elif kind == "sin índice":
                r.index.unlink(missing_ok=True)
            elif kind == "replace":  # configuración local: refs/replace no cambia el objeto auditado
                sh(root, "replace", "-f", commits["borra"], commits["prorroga"])

        verdicts = {}
        for (rng, code), checkout, kind in itertools.product(ranges, list(commits), ("limpio", "índice roto", "sin índice", "replace")):
            sh(root, "checkout", "-q", "-f", "--detach", commits[checkout])
            sh(root, "clean", "-qfd")
            for ref in sh(root, "replace", "-l").split():
                sh(root, "replace", "-d", ref)
            dirty(kind)
            with self.subTest(range=rng, checkout=checkout, variant=kind):
                got = r.run("--range", rng, "--today", "2026-12-11", "--window", "3")
                self.assertEqual(got[0], code, got[1])
                self.assertEqual(verdicts.setdefault(rng, got), got)  # misma salida, no solo mismo código
        self.assertEqual(len(verdicts), len(ranges))
        r.close()

    # N05: forma de los eventos de history, en cualquier modo.
    def test_history_events_have_a_shape(self):
        ok = [[], [self.E0], [self.E0, {"at": "2026-12-11", "event": "x"}]]
        bad = [{}, None, [], "texto", 1, {"at": "2026-12-11"}, {"event": "x"}, {"at": "ayer", "event": "x"},
               {"at": 20261211, "event": "x"}, {"at": "2026-12-11", "event": ""}, {"at": "2026-12-11", "event": None},
               {"at": "2026-12-11", "event": "x", "evidence": ""}, {"at": "2026-12-11", "event": "x", "evidence": None},
               {"at": "2026-12-11", "event": "x", "evidence": 5}, {"at": "2026-12-11", "event": "x", "otro": 1}]
        histories = [(h, True) for h in ok] + [([ev], False) for ev in bad] + [([self.E0, ev], False) for ev in bad]
        histories += [({}, False), ("x", False), (None, False)]
        for hist, valid in histories:
            with self.subTest(history=hist):
                it = item(history=hist)
                if valid:
                    pt.validate_item(it, "w")
                else:
                    self.assertRaises(pt.DataError, pt.validate_item, it, "w")
        # Por CLI: un evento ilegible es exit 2 también en --digest, no AttributeError.
        r = Repo([item(id="n", history=[None])])
        for args in (("--paths",), ("--digest",)):
            code, out = r.run(*args, "--today", "2026-12-11")
            self.assertEqual(code, 2, out)
            self.assertIn("history[0]", out)
        r.close()

    # N05: una reapertura necesita evidencia materialmente nueva.
    def test_reopen_needs_new_evidence(self):
        closed = item(id="z", dueAt="2026-12-10", reviewAt="2026-12-10", status="closed", verification="v1",
                      evidenceRevision="r1", history=[self.E0])
        ev = lambda e: {"at": "2026-12-11", "event": "reabierto", **({"evidence": e} if e is not None else {})}
        cases = {  # nombre: (history nueva, evidenceRevision, válido)
            "sin evento": ([self.E0], "r1", False),
            "evento sin evidencia": ([self.E0, ev(None)], "r2", False),
            "evidencia repetida de history": ([self.E0, ev("e0")], "r2", False),
            "evidencia = verificación del cierre": ([self.E0, ev("v1")], "r2", False),
            "evidencia = evidenceRevision anterior": ([self.E0, ev("r1")], "r2", False),
            "evidencia nueva, misma evidenceRevision": ([self.E0, ev("e1")], "r1", False),
            "evidencia nueva, sin evidenceRevision": ([self.E0, ev("e1")], None, False),
            "historia reescrita": ([ev("e1")], "r2", False),
            "evidencia nueva y revisión nueva": ([self.E0, ev("e1")], "r2", True),
            "dos eventos, uno nuevo": ([self.E0, ev("e0"), ev("e1")], "r2", True),
        }
        reopened = {"open": {}, "resolved": {"closure": "c"}, "blocked": {"blockedBy": "otro"}}
        r = Repo([closed])
        r.commit("base")
        for (name, (hist, rev, valid)), (status, extra) in itertools.product(cases.items(), reopened.items()):
            it = dict(closed, status=status, history=hist, **extra)
            it.pop("evidenceRevision")
            if rev:
                it["evidenceRevision"] = rev
            r.write([it])
            r.commit(name)
            code, out = r.run("--range", "HEAD~1...HEAD", "--today", "2026-12-11")
            subprocess.run(["git", "reset", "-q", "--hard", "HEAD~1"], cwd=r.root, check=True)
            with self.subTest(case=name, status=status):
                self.assertEqual(code, 0 if valid else 2, out)
        # Un ítem sin evidenceRevision se reabre con un evento de evidencia nueva.
        plain = item(id="p", status="closed", verification="v1")
        r.write([plain])
        r.commit("plain")
        for hist, valid in (([], False), ([ev("v1")], False), ([ev("e9")], True)):
            r.write([dict(plain, status="open", history=hist)])
            r.commit("reabre plain")
            code, out = r.run("--range", "HEAD~1...HEAD")
            subprocess.run(["git", "reset", "-q", "--hard", "HEAD~1"], cwd=r.root, check=True)
            self.assertEqual(code, 0 if valid else 2, out)
        r.close()

    # N06: el primer índice no está exento; sin registro no hay autoridad.
    def test_first_index_is_validated(self):
        documented = item(id="t", dueAt="2027-01-21", reviewAt="2027-01-21", extensions=[self.ext("2027-01-18", "2027-01-21")])
        plain = item(id="t", dueAt="2027-01-18", reviewAt="2027-01-18")
        for base_registry, head_registry, it, expect in itertools.product((True, False), (True, False), (documented, plain), (None,)):
            r = Repo([])
            r.index.unlink()
            (r.root / "README.md").write_text("x", encoding="utf-8")
            if base_registry:
                r.decisions("VCX-D099", about="prórroga de t hasta 2027-01-21")
            r.commit("base sin índice")
            if head_registry and not base_registry:
                r.decisions("VCX-D099", about="prórroga de t hasta 2027-01-21")
            if not head_registry and base_registry:
                (r.root / pt.DECISIONS).unlink()
            r.write([it])
            r.commit("primer índice")
            code, out = r.run("--range", "HEAD~1...HEAD", "--today", "2027-01-01")
            with self.subTest(base_registry=base_registry, head_registry=head_registry, extensions=bool(it.get("extensions"))):
                self.assertEqual(code, 2 if it.get("extensions") else 0, out)
            r.close()
        # Una prórroga existente pierde validez si el extremo auditado ya no tiene su fila.
        r = Repo([documented])
        r.decisions("VCX-D099", about="prórroga de t hasta 2027-01-21")
        r.commit("base")
        r.decisions("VCX-D100", about="otra cosa")
        r.commit("se quita la fila")
        code, out = r.run("--range", "HEAD~1...HEAD")
        self.assertEqual(code, 2, out)
        self.assertIn("VCX-D099, que no está", out)
        r.close()

    # N14: un cierre verificado es novedad aunque el ítem ya no esté activo.
    def test_codex_n14_counterexample(self):
        it = item(id="c", reviewAt="2026-12-01", dueAt="2026-12-01", authority="A2", history=[self.E0])
        load = lambda raw: [pt.validate_item(raw, "c")]
        _, snap = pt.digest(load(it), D("2026-12-11"), 14, None)
        seen = {"snapshotVersion": 2, "markedAt": "2026-12-11", "snapshot": snap}
        lines, snap2 = pt.digest(load(dict(it, status="closed", verification="fixture")), D("2026-12-11"), 14, seen)
        self.assertIn("Cierres verificados:", lines)
        self.assertTrue(any("cerrado con verificación: fixture" in l for l in lines), lines)
        # Ya presentado: no se repite, ni cuando sus fechas cambian de estado con el día.
        seen = {"snapshotVersion": 2, "markedAt": "2026-12-11", "snapshot": snap2}
        for day in ("2026-12-11", "2026-12-20", "2027-03-01"):
            self.assertEqual(pt.digest(load(dict(it, status="closed", verification="fixture")), D(day), 14, seen)[0],
                             ["Crianza: sin novedades desde 2026-12-11."])

    # H6, M4 y N14 juntos: secuencias generadas de transiciones.
    def test_digest_generated_transitions(self):
        window = 3

        def state(when, today):  # oráculo independiente de date_state
            days = (D(when) - today).days
            return "vencido" if days < 0 else "vence hoy" if days == 0 else "próximo" if days <= window else None

        def view(raw, today):
            v = {k: raw.get(k) for k in ("status", "severity", "reviewAt", "dueAt", "verification", "evidenceRevision")}
            v["events"] = len(raw.get("history", []))
            v["states"] = None if raw["status"] == "closed" else (state(raw["reviewAt"], today), state(raw["dueAt"], today))
            return v

        def expected_tokens(old, new):
            if old is None:
                return ["nuevo"]
            if old == new or (old["status"] == new["status"] == "closed" and dict(old, states=None) == dict(new, states=None)):
                return None
            tokens = []
            if new["status"] == "closed" and old["status"] != "closed":
                tokens.append("cerrado con verificación")
            if old["status"] == "closed" and new["status"] != "closed":
                tokens.append("reabierto")
            if old["severity"] != new["severity"]:
                tokens.append(f"severidad: {old['severity']} → {new['severity']}")
            if old["reviewAt"] != new["reviewAt"]:
                tokens.append("recordatorio")
            if new["states"] and old["states"] and old["states"][1] != new["states"][1]:
                tokens.append("vencimiento")
            return tokens

        total = news_seen = 0
        for seed in range(60):
            rnd = random.Random(seed)
            today, items, step = D("2026-12-01"), {}, 0
            seen, marked_view = None, {}
            for step in range(30):
                op = rnd.choice(("open", "open", "severity", "remind", "advance", "advance", "close", "reopen", "noop"))
                live = [k for k, v in items.items() if v["status"] != "closed"]
                closed = [k for k, v in items.items() if v["status"] == "closed"]
                if op == "open" or not items:
                    due = str(today + dt.timedelta(days=rnd.randint(-2, 6)))
                    items[f"i{len(items)}"] = item(id=f"i{len(items)}", reviewAt=due, dueAt=due, status="open",
                                                   severity=rnd.choice(pt.SEVERITIES), authority=rnd.choice(("A2", "A0")))
                elif op == "severity":
                    k = rnd.choice(list(items))
                    items[k]["severity"] = rnd.choice([s for s in pt.SEVERITIES if s != items[k]["severity"]])
                elif op == "remind" and live:
                    k = rnd.choice(live)
                    items[k]["reviewAt"] = str(today + dt.timedelta(days=rnd.choice([d for d in range(0, 7) if str(today + dt.timedelta(days=d)) != items[k]["reviewAt"]])))
                elif op == "advance":
                    today += dt.timedelta(days=rnd.randint(1, 3))
                elif op == "close" and live:
                    k = rnd.choice(live)
                    items[k].update(status="closed", verification=f"v{step}")
                    items[k].setdefault("history", []).append({"at": str(today), "event": "cerrado", "evidence": f"v{step}"})
                elif op == "reopen" and closed:
                    k = rnd.choice(closed)
                    items[k].update(status="open", evidenceRevision=f"r{step}")
                    items[k]["history"].append({"at": str(today), "event": "reabierto", "evidence": f"e{step}"})
                loaded = [pt.validate_item(json.loads(json.dumps(v)), k) for k, v in items.items()]
                lines, snap = pt.digest(loaded, today, window, seen)
                current = {k: view(v, today) for k, v in items.items()}
                if seen is not None:
                    expect = {k: t for k, t in ((k, expected_tokens(marked_view.get(k), current[k])) for k in items) if t is not None}
                    with self.subTest(seed=seed, step=step, op=op):
                        for k in items:  # cada ítem, a lo sumo una vez
                            hits = [l for l in lines if l.startswith(f"  - {k} (")]
                            self.assertEqual(len(hits), 1 if k in expect else 0, (k, lines))
                            for token in expect.get(k, []):
                                self.assertIn(token, hits[0])
                        if not expect:
                            self.assertEqual(lines, [f"Crianza: sin novedades desde {seen['markedAt']}."])
                    news_seen += len(expect)
                total += 1
                if rnd.random() < 0.7:  # a veces el Owner no mira: los cambios se acumulan
                    seen, marked_view = {"snapshotVersion": 2, "markedAt": str(today), "snapshot": snap}, current
                    self.assertEqual(pt.digest(loaded, today, window, seen)[0], [f"Crianza: sin novedades desde {today}."])
        self.assertGreater(total, 1500)
        self.assertGreater(news_seen, 500)


if __name__ == "__main__":
    result = unittest.main(exit=False, verbosity=1).result
    sys.exit(0 if result.wasSuccessful() else 1)
