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
        r.write([item(dueAt="2026-12-24", reviewAt="2026-12-24", extensions=[{"from": "2026-12-10", "to": "2026-12-24", "decision": "VCX-D999"}])])
        r.commit("prórroga del Owner")
        self.assertEqual(r.run("--range", "HEAD~1...HEAD", "--today", "2026-12-11")[0], 0)
        # Reescribir una prórroga anterior no.
        r.write([item(dueAt="2026-12-24", reviewAt="2026-12-24", extensions=[{"from": "2026-12-10", "to": "2026-12-24", "decision": "otra"}])])
        r.commit("reescritura")
        code, out = r.run("--range", "HEAD~1...HEAD")
        self.assertEqual(code, 2)
        self.assertIn("se reescribió una prórroga", out)
        r.close()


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


if __name__ == "__main__":
    result = unittest.main(exit=False, verbosity=1).result
    sys.exit(0 if result.wasSuccessful() else 1)
