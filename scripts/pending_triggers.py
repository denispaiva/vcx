#!/usr/bin/env python3
"""Recordatorio de pendientes con disparador: avisa, nunca decide ni bloquea.

Lee dos fuentes, sin copiarlas:
- docs/decisions/pending-triggers.json: pendientes y hallazgos con rutas disparadoras,
  fechas y estado de cierre.
- docs/tooling/evaluations/*.evaluation.json: humanDecision.reviewAt y expiresAt.

Avisa cuando un cambio toca una ruta disparadora o cuando una fecha venció o vence
dentro de la ventana. Diseño y decisión: VCX-D058 y su extensión para el cierre de
hallazgos, VCX-D087, en docs/decisions/README.md.

Fechas: el día es el de Córdoba (UTC-3, sin horario de verano desde 2009), no el de
UTC; de noche UTC ya es mañana y un pendiente que vence hoy figuraba como vencido.

Estados (VCX-D087): `open`, `blocked`, `resolved` (resuelto pendiente de verificación)
y `closed`. El estado de resolución se informa aparte del vencimiento. `dueAt` es el
vencimiento original y no se mueve sin una prórroga decidida por el Owner
(`extensions`); `reviewAt` es el próximo recordatorio.

Modos:
- por defecto, --staged, --range, --paths: avisos, como en VCX-D058.
- --digest: resumen para el Owner; con --state muestra solo las novedades desde la
  última marca, y --mark-seen guarda la marca (archivo local, fuera del repositorio).
- --record ARCHIVO.json: registra un hallazgo (A0) con deduplicación por huella y
  reapertura ante evidencia nueva. Escritura atómica.

Salida: 0 siempre que los datos sean válidos, haya o no avisos; 2 si una fuente es
inválida, incluida una prórroga sin decisión en --range. El hook pre-commit ignora el
código (falla abierto); la CI lo respeta.
"""
import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

TRIGGERS = Path("docs/decisions/pending-triggers.json")
DECISIONS = Path("docs/decisions/README.md")
DECISION_ID = re.compile(r"VCX-D\d{3}\Z")
EVALUATIONS = Path("docs/tooling/evaluations")
CORDOBA = dt.timezone(dt.timedelta(hours=-3), "America/Argentina/Cordoba")
STATUSES = ("open", "blocked", "resolved", "closed")
AUTHORITIES = ("A0", "A1", "A2")
SEVERITIES = ("alta", "media", "baja")
STATUS_TEXT = {"open": "abierto", "blocked": "bloqueado", "resolved": "resuelto, pendiente de verificación", "closed": "cerrado"}


class DataError(Exception):
    pass


def today_cordoba(now=None):
    return (now or dt.datetime.now(dt.timezone.utc)).astimezone(CORDOBA).date()


def glob_regex(pattern):
    """Glob con `**` que cruza carpetas y `*` que no; se ancla a la ruta completa."""
    out, i = "", 0
    while i < len(pattern):
        if pattern.startswith("**/", i):
            out, i = out + "(?:.*/)?", i + 3
        elif pattern.startswith("**", i):
            out, i = out + ".*", i + 2
        elif pattern[i] == "*":
            out, i = out + "[^/]*", i + 1
        elif pattern[i] == "?":
            out, i = out + "[^/]", i + 1
        else:
            out, i = out + re.escape(pattern[i]), i + 1
    return re.compile(out + r"\Z")


def parse_date(value, where):
    try:
        return dt.date.fromisoformat(str(value)[:10])
    except ValueError:
        raise DataError(f"{where}: fecha inválida {value!r}")


def read_index(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise DataError(f"{TRIGGERS}: JSON inválido ({e})")
    if data.get("schemaVersion") not in (1, 2) or not isinstance(data.get("items"), list):
        raise DataError(f"{TRIGGERS}: se espera schemaVersion 1 o 2 y una lista items")
    return data


def registered_decisions(root):
    """Filas del registro de decisiones, por ID: {"VCX-Dnnn": texto de la fila}.
    None si el registro no está. Que una prórroga nombre una fila existente que
    menciona el pendiente y la fecha nueva se comprueba; que el Owner la haya
    decidido lo acredita esa fila, no este script."""
    path = root / DECISIONS
    if not path.exists():
        return None
    rows = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\| *\[?(VCX-D\d{3})\b", line)
        if m:
            rows[m.group(1)] = line
    return rows


def validate_item(it, where, decisions=None):
    """Valida un ítem y devuelve su forma evaluable. Los campos de cierre son opcionales.
    `decisions`: filas del registro por ID; None si el registro no está disponible.
    Sin registro, un ítem sin prórrogas se valida igual, pero una prórroga falla
    cerrado: su autoridad no se puede verificar (revisión de Codex del 2026-12-11,
    segundo ciclo: la ausencia del registro desactivaba la comprobación)."""
    for key in ("id", "decision", "title", "reviewAt"):
        if not isinstance(it.get(key), str) or not it[key].strip():
            raise DataError(f"{where}: falta {key}")
    paths = it.get("paths", [])
    if not isinstance(paths, list) or not all(isinstance(p, str) and p for p in paths):
        raise DataError(f"{where}: paths debe ser una lista de globs")
    status = it.get("status", "open")
    if status not in STATUSES:
        raise DataError(f"{where}: status {status!r} no es {', '.join(STATUSES)}")
    if status == "blocked" and not str(it.get("blockedBy", "")).strip():
        raise DataError(f"{where}: un pendiente bloqueado nombra qué lo bloquea (blockedBy)")
    if status == "closed" and not str(it.get("verification", "")).strip():
        raise DataError(f"{where}: un cierre necesita la evidencia de verificación (verification)")
    if "authority" in it and it["authority"] not in AUTHORITIES:
        raise DataError(f"{where}: authority {it['authority']!r} no es {', '.join(AUTHORITIES)}")
    if "severity" in it and it["severity"] not in SEVERITIES:
        raise DataError(f"{where}: severity {it['severity']!r} no es {', '.join(SEVERITIES)}")
    review = parse_date(it["reviewAt"], where)
    due = parse_date(it["dueAt"], where) if it.get("dueAt") else None
    exts = it.get("extensions", [])
    if not isinstance(exts, list):
        raise DataError(f"{where}: extensions debe ser una lista")
    for n, e in enumerate(exts):
        if not isinstance(e, dict) or not all(str(e.get(k, "")).strip() for k in ("from", "to", "decision")):
            raise DataError(f"{where}: extensions[{n}] necesita from, to y decision (prórroga del Owner)")
        if parse_date(e["to"], where) <= parse_date(e["from"], where):
            raise DataError(f"{where}: extensions[{n}] no extiende: `to` tiene que ser posterior a `from`")
        if e.get("authority") != "A2":
            raise DataError(f"{where}: extensions[{n}] tiene que declarar authority A2: solo el Owner prorroga")
        if not DECISION_ID.match(e["decision"]):
            raise DataError(f"{where}: extensions[{n}].decision tiene que ser un ID del registro (VCX-Dnnn), no texto libre: {e['decision']!r}")
        if decisions is None:
            raise DataError(f"{where}: extensions[{n}] cita {e['decision']}, pero no se puede leer {DECISIONS}: sin el registro, la autoridad de una prórroga no se verifica")
        if e["decision"] not in decisions:
            raise DataError(f"{where}: extensions[{n}] cita {e['decision']}, que no está en {DECISIONS}")
        # Que la decisión exista no prueba que autorice esta prórroga: su fila
        # tiene que nombrar el pendiente y la fecha nueva.
        row = decisions[e["decision"]]
        if not re.search(rf"(?<![\w-]){re.escape(it['id'])}(?![\w-])", row) or str(e["to"])[:10] not in row:
            raise DataError(f"{where}: extensions[{n}] cita {e['decision']}, pero su fila no nombra el pendiente {it['id']} y la fecha {str(e['to'])[:10]}: no acredita esta prórroga")
    if exts and (due is None or str(due) != exts[-1]["to"][:10]):
        raise DataError(f"{where}: dueAt tiene que ser el `to` de la última prórroga")
    for n in range(1, len(exts)):
        if exts[n]["from"][:10] != exts[n - 1]["to"][:10]:
            raise DataError(f"{where}: extensions[{n}] no continúa la prórroga anterior")
    if due and due != review:
        dates = [("recordatorio", review), ("vencimiento", due)]
    else:
        dates = [("vencimiento" if due else "revisión", due or review)]
    return {
        "id": it["id"], "ref": it["decision"], "title": it["title"],
        "paths": [(p, glob_regex(p)) for p in paths],
        "dates": dates, "status": status, "raw": it,
    }


def load_items(root):
    items = []
    path = root / TRIGGERS
    decisions = registered_decisions(root)
    if path.exists():
        data = read_index(path)
        seen, prints = set(), {}
        for n, it in enumerate(data["items"]):
            where = f"{TRIGGERS} items[{n}]"
            if not isinstance(it, dict):
                raise DataError(f"{where}: se espera un objeto")
            item = validate_item(it, where, decisions)
            if it["id"] in seen:
                raise DataError(f"{where}: id repetido {it['id']}")
            seen.add(it["id"])
            fp = it.get("fingerprint")
            if fp and item["status"] != "closed":
                if fp in prints:
                    raise DataError(f"{where}: huella repetida con {prints[fp]}: el mismo evento ya está registrado")
                prints[fp] = it["id"]
            items.append(item)
    folder = root / EVALUATIONS
    for f in sorted(folder.glob("*.evaluation.json")) if folder.is_dir() else []:
        rel = f.relative_to(root).as_posix()
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            raise DataError(f"{rel}: JSON inválido ({e})")
        cid = (d.get("candidate") or {}).get("id") or f.name.split(".")[0]
        status = (d.get("humanDecision") or {}).get("status") or d.get("status") or "sin decisión"
        dates = []
        review = (d.get("humanDecision") or {}).get("reviewAt")
        if review:
            dates.append(("revisión", parse_date(review, rel)))
        if d.get("expiresAt"):
            dates.append(("vencimiento", parse_date(d["expiresAt"], rel)))
        if dates:
            items.append({"id": f"tooling:{cid}", "ref": rel, "title": f"evaluación de {cid} ({status})",
                          "paths": [], "dates": dates, "status": "open", "raw": {}})
    return items


def git(root, *args):
    return subprocess.run(["git", *args], cwd=root, capture_output=True, check=True).stdout


def changed_paths(root, staged, rng):
    out = git(root, "diff", "--cached", "--name-only", "-z") if staged else git(root, "diff", "--name-only", "-z", rng)
    return [p for p in out.decode("utf-8", "surrogateescape").split("\0") if p]


def history_problems(root, rng, items):
    """Integridad del índice respecto de la base del rango (VCX-D058, VCX-D087).

    - Un pendiente no desaparece: se cierra (status closed con verification).
    - Un cierre no se revierte sin un evento nuevo en history (reapertura).
    - `dueAt` no cambia sin una prórroga nueva; la primera prórroga nueva parte del
      vencimiento efectivo anterior (`from` = dueAt de la base) y las anteriores no
      se editan. Un pendiente nuevo no trae prórrogas.
    - Migración desde el esquema 1: sin dueAt en la base, el vencimiento original es
      su reviewAt.
    Ninguna extensión de vencimiento es automática."""
    base = rng.split("...")[0].split("..")[0]
    if "..." in rng:
        try:
            base = git(root, "merge-base", base, rng.split("...")[1] or "HEAD").decode().strip()
        except subprocess.CalledProcessError:
            pass
    try:
        old = json.loads(git(root, "show", f"{base}:{TRIGGERS.as_posix()}").decode("utf-8"))
    except subprocess.CalledProcessError:
        return []  # la base no tiene índice: nada que preservar
    except json.JSONDecodeError:
        return [f"el índice de la base ({base}) no es JSON válido: no se puede comprobar la historia"]
    before = {it.get("id"): it for it in old.get("items", []) if isinstance(it, dict)}
    now = {item["id"]: item["raw"] for item in items if not item["id"].startswith("tooling:")}
    problems = []
    for pid, prev in before.items():
        if pid not in now:
            problems.append(f"{pid}: desapareció del índice; un pendiente se cierra (status closed y verification), no se borra")
    for pid, raw in now.items():
        prev = before.get(pid)
        exts = raw.get("extensions", [])
        if not prev:
            if exts:
                problems.append(f"{pid}: un pendiente nuevo no trae prórrogas; su vencimiento original es su dueAt")
            continue
        prev_exts = prev.get("extensions", [])
        if prev.get("status") == "closed" and raw.get("status", "open") != "closed" and len(raw.get("history", [])) <= len(prev.get("history", [])):
            problems.append(f"{pid}: estaba cerrado y se reabrió sin un evento en history")
        if exts[: len(prev_exts)] != prev_exts:
            problems.append(f"{pid}: se reescribió una prórroga anterior; las prórrogas se agregan, no se editan")
            continue
        prev_hist = prev.get("history", []) if isinstance(prev.get("history"), list) else []
        if raw.get("history", [])[: len(prev_hist)] != prev_hist:
            problems.append(f"{pid}: se editó o se quitó un evento de history; la historia se agrega, no se reescribe")
        # Vencimiento efectivo: dueAt, o reviewAt en un ítem del esquema 1. No se
        # mueve ni se borra sin una prórroga nueva (revisión de Codex del
        # 2026-12-11, segundo ciclo: quitar dueAt salteaba la comprobación).
        prev_due = str(prev.get("dueAt") or prev.get("reviewAt") or "")[:10]
        now_due = str(raw.get("dueAt") or raw.get("reviewAt") or "")[:10]
        if prev.get("dueAt") and not raw.get("dueAt"):
            problems.append(f"{pid}: se quitó dueAt ({prev_due}); el vencimiento original no se borra")
        added = exts[len(prev_exts):]
        if not added:
            if prev_due and now_due != prev_due:
                problems.append(f"{pid}: el vencimiento efectivo pasó de {prev_due} a {now_due} sin una prórroga registrada (extensions con decision del Owner)")
            continue
        if added[0]["from"][:10] != str(prev_due)[:10]:
            problems.append(f"{pid}: la prórroga nueva parte de {added[0]['from']}, pero el vencimiento efectivo anterior era {prev_due}")
    return problems


def plural(n):
    return f"{n} día" if n == 1 else f"{n} días"


def date_state(when, today, window):
    days = (when - today).days
    if days < 0:
        return "vencido", f"venció el {when} (hace {plural(-days)})"
    if days == 0:
        return "vence hoy", f"vence hoy, {when}"
    if days <= window:
        return "próximo", f"el {when} (en {plural(days)})"
    return None, None


def evaluate(items, paths, today, window):
    alerts = []
    for it in items:
        if it["status"] == "closed":
            continue
        hits = sorted({p for p in paths for _, rx in it["paths"] if rx.match(p)})
        if hits:
            alerts.append(("disparo", it, f"el cambio toca {', '.join(hits[:5])}" + (" y más" if len(hits) > 5 else "")))
        for label, when in it["dates"]:
            kind, why = date_state(when, today, window)
            if kind:
                alerts.append((kind, it, f"{label} {why}"))
        if it["status"] == "blocked":
            alerts.append(("bloqueado", it, f"bloqueado por {it['raw']['blockedBy']}"))
        elif it["status"] == "resolved":
            alerts.append(("resuelto", it, "resuelto, pendiente de verificación" + (f": {it['raw']['closure']}" if it["raw"].get("closure") else "")))
    order = {"disparo": 0, "vencido": 1, "vence hoy": 2, "bloqueado": 3, "resuelto": 4, "próximo": 5}
    return sorted(alerts, key=lambda a: (order[a[0]], a[1]["id"]))


# --- Resumen para el Owner (VCX-D087, presentación) ---------------------------------

def worst_state(it, today, window):
    states = [date_state(d, today, window)[0] for _, d in it["dates"]]
    for s in ("vencido", "vence hoy", "próximo"):
        if s in states:
            return s
    return None


def date_states(it, today, window):
    """Estado temporal de cada fecha por separado (recordatorio, vencimiento): un
    recordatorio vencido no oculta que el vencimiento llegó (revisión de Codex del
    2026-12-11, segundo ciclo)."""
    return [[label, str(d), date_state(d, today, window)[0]] for label, d in it["dates"]]


def snapshot(items, today, window):
    """Lo que, si cambia, el Owner tiene que volver a ver. Incluye el estado temporal
    derivado del día de cada fecha (próximo, vence hoy, vencido): un vencimiento
    ocurre sin que el archivo cambie (revisión de Codex del 2026-12-11)."""
    keys = ("severity", "authority", "action", "blockedBy", "evidenceRevision", "closure", "verification", "owner")
    return {it["id"]: {"status": it["status"], "dates": date_states(it, today, window),
                       "history": len(it["raw"].get("history", [])),
                       **{k: it["raw"].get(k) for k in keys if it["raw"].get(k) is not None}}
            for it in items}


def digest(items, today, window, seen=None):
    """Lo que el Owner necesita ver primero. Con `seen` (la marca anterior), solo lo
    nuevo o cambiado, incluidos los cambios de día; sin novedades devuelve una línea,
    no el reporte completo."""
    live = [it for it in items if it["status"] != "closed"]
    snap = snapshot(items, today, window)
    before = (seen or {}).get("snapshot", {})
    changed = set(snap) if seen is None else {k for k, v in snap.items() if before.get(k) != v}
    since = (seen or {}).get("markedAt", "la última revisión")
    if seen is not None and not changed:
        return [f"Crianza: sin novedades desde {since}."], snap

    def worst(it):
        return worst_state(it, today, window)

    sections = [
        ("Decisiones del Owner", [it for it in live if it["raw"].get("authority") == "A2" and it["status"] in ("open", "resolved") and worst(it) in ("vencido", "vence hoy")]),
        ("Riesgos importantes", [it for it in live if it["raw"].get("severity") == "alta" and it["status"] != "resolved"]),
        ("Bloqueos", [it for it in live if it["status"] == "blocked"]),
        ("Resueltos, pendientes de verificación", [it for it in live if it["status"] == "resolved"]),
        ("Vencidos o que vencen hoy, sin autoridad asignada", [it for it in live if not it["raw"].get("authority") and worst(it) in ("vencido", "vence hoy")]),
    ]
    lines, shown = [], set()
    for title, group in sections:
        group = [it for it in group if it["id"] not in shown and it["id"] in changed]
        if not group:
            continue
        lines.append(f"{title}:")
        for it in group:
            shown.add(it["id"])
            raw = it["raw"]
            states = date_states(it, today, window)
            temporal = [st if len(states) == 1 else f"{label} {st}" for label, _, st in states if st]
            state = " · ".join([STATUS_TEXT[it["status"]], *temporal])
            action = f" Recomendación: {raw['action']}" if raw.get("action") else ""
            lines.append(f"  - {it['id']} ({state}; {it['ref']}): {it['title']}.{action}")
    # Acciones nuevas: entradas de history más allá de las ya vistas, no por fecha
    # (dos eventos del mismo día que la marca no se pierden).
    acted = [(it, h) for it in items for h in it["raw"].get("history", [])[before.get(it["id"], {}).get("history", 0):]]
    if acted:
        lines.append("Acciones registradas desde la última revisión:")
        for it, h in acted:
            lines.append(f"  - {it['id']}: {h.get('event')} el {h.get('at')}" + (f" ({h['evidence']})" if h.get("evidence") else ""))
    if not lines:
        lines = [f"Crianza: sin novedades que requieran al Owner desde {since}." if seen is not None else "Crianza: nada que requiera al Owner."]
    return lines, snap


# --- Registro de hallazgos (A0) ------------------------------------------------------

def write_atomic(path, data):
    """Escribe en un temporal y renombra: un corte no deja el índice a medias."""
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".pending-", suffix=".json")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def record(root, finding, today):
    """Registra un hallazgo. Idempotente: el mismo evento (huella) no se duplica.
    Un hallazgo cerrado se reabre solo con evidencia materialmente distinta
    (`evidenceRevision` nueva); con la misma, no cambia nada.
    Devuelve (acción, id)."""
    path = root / TRIGGERS
    data = read_index(path) if path.exists() else {"schemaVersion": 2, "items": []}
    if not str(finding.get("fingerprint", "")).strip():
        raise DataError("un hallazgo necesita fingerprint: la identidad del evento que lo detectó")
    if finding.get("authority") == "A1" and not str(finding.get("authorization", "")).strip():
        raise DataError("A1 exige la autorización vigente que cubre la acción (authorization)")
    match = next((it for it in data["items"] if it.get("fingerprint") == finding["fingerprint"]), None)
    if match and match.get("status", "open") != "closed":
        return "ya registrado", match["id"]
    if match:
        if finding.get("evidenceRevision") and finding["evidenceRevision"] != match.get("evidenceRevision"):
            match["status"] = "open"
            match["evidenceRevision"] = finding["evidenceRevision"]
            match.setdefault("history", []).append({"at": str(today), "event": "reabierto", "evidence": finding.get("evidence", finding["evidenceRevision"])})
            validate_item(match, f"{TRIGGERS} {match['id']}", registered_decisions(root))
            data["schemaVersion"] = 2
            write_atomic(path, data)
            return "reabierto", match["id"]
        return "cerrado, misma evidencia", match["id"]
    if any(it.get("id") == finding.get("id") for it in data["items"]):
        raise DataError(f"id repetido {finding.get('id')} con otra huella: elegir otro id")
    item = {"status": "open", "detectedAt": str(today), **finding}
    item.setdefault("reviewAt", item.get("dueAt", str(today)))
    validate_item(item, f"hallazgo {item.get('id')}", registered_decisions(root))
    data["items"].append(item)
    data["schemaVersion"] = 2
    write_atomic(path, data)
    return "registrado", item["id"]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    src = ap.add_mutually_exclusive_group()
    src.add_argument("--staged", action="store_true", help="rutas del índice de Git (pre-commit)")
    src.add_argument("--range", help="rango de Git, p. ej. BASE...HEAD (CI)")
    src.add_argument("--paths", nargs="*", help="rutas explícitas (pruebas)")
    src.add_argument("--digest", action="store_true", help="resumen para el Owner")
    src.add_argument("--record", type=Path, help="registra el hallazgo de un archivo JSON (A0)")
    ap.add_argument("--root", type=Path, help="raíz del repositorio; por defecto la de Git")
    ap.add_argument("--today", help="fecha de referencia AAAA-MM-DD; por defecto hoy en Córdoba")
    ap.add_argument("--window", type=int, default=14, help="días de anticipación para «próximo»; 0 lo desactiva")
    ap.add_argument("--github", action="store_true", help="anotaciones y resumen de GitHub Actions")
    ap.add_argument("--state", type=Path, help="con --digest: marca de la última revisión (archivo local)")
    ap.add_argument("--mark-seen", action="store_true", help="con --digest y --state: guarda la marca")
    a = ap.parse_args(argv)

    root = a.root or Path(subprocess.run(["git", "rev-parse", "--show-toplevel"],
                                         capture_output=True, text=True, check=True).stdout.strip())
    today = dt.date.fromisoformat(a.today) if a.today else today_cordoba()
    try:
        if a.record:
            finding = json.loads(a.record.read_text(encoding="utf-8"))
            action, fid = record(root, finding, today)
            print(f"{action}: {fid}")
            return 0
        items = load_items(root)
        problems = history_problems(root, a.range, items) if a.range else []
        if problems:
            raise DataError("; ".join(problems))
    except (DataError, json.JSONDecodeError, OSError) as e:
        print(f"✖ pendientes: {e}", file=sys.stderr)
        if a.github:
            print(f"::error title=Pendientes con disparador::{e}")
        return 2

    if a.digest:
        seen = None
        if a.state and a.state.exists():
            try:
                seen = json.loads(a.state.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                seen = None  # una marca ilegible muestra el resumen completo, no silencio
        lines, snap = digest(items, today, a.window, seen)
        print("\n".join(lines))
        if a.mark_seen and a.state:
            a.state.parent.mkdir(parents=True, exist_ok=True)
            write_atomic(a.state, {"today": str(today), "markedAt": str(today), "snapshot": snap})
        return 0

    paths = a.paths if a.paths is not None else (
        changed_paths(root, a.staged, a.range) if (a.staged or a.range) else [])
    alerts = evaluate(items, paths, today, a.window)

    if not alerts:
        if a.github:
            print("Sin pendientes disparados ni fechas en la ventana.")
        return 0
    lines = [f"{kind.upper():9} {it['id']} · {it['title']}: {why}. Fuente: {it['ref']}" for kind, it, why in alerts]
    if a.github:
        for kind, it, why in alerts:
            print(f"::warning title=Pendiente {kind}: {it['id']}::{it['title']}: {why}. Fuente: {it['ref']}")
        summary = os.environ.get("GITHUB_STEP_SUMMARY")
        if summary:
            with open(summary, "a", encoding="utf-8") as fh:
                fh.write("### Pendientes con disparador\n\n| Tipo | Pendiente | Motivo | Fuente |\n|---|---|---|---|\n")
                for kind, it, why in alerts:
                    fh.write(f"| {kind} | `{it['id']}` {it['title']} | {why} | `{it['ref']}` |\n")
                fh.write("\nSolo recuerda: retomar, extender o descartar se decide y se registra en la fuente.\n")
    else:
        print("ℹ Pendientes para validar (no bloquea; decidir y registrar en la fuente):", file=sys.stderr)
        for line in lines:
            print("  " + line, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
