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
- por defecto, --staged, --paths: avisos sobre el árbol de trabajo, como en VCX-D058.
- --range A..B o A...B: avisos y control de historia sobre los objetos de Git. Índice,
  registro de decisiones y evaluaciones se leen de B (y de la base: A, o la base común
  con `...`), nunca del checkout: el mismo rango da el mismo veredicto con cualquier
  checkout (revisión de Codex del 2026-12-12, N04).
- --digest: resumen para el Owner; con --state muestra solo las novedades desde la
  última marca, y --mark-seen guarda la marca (archivo local, fuera del repositorio).
- --record ARCHIVO.json: registra un hallazgo (A0) con deduplicación por huella y
  reapertura ante evidencia nueva. Escritura atómica.

Salida: 0 siempre que los datos sean válidos, haya o no avisos; 2 si una fuente es
inválida, incluida una prórroga sin decisión en --range, o si el rango no se resuelve.
El hook pre-commit ignora el código (falla abierto); la CI lo respeta.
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
    if not isinstance(value, str):
        raise DataError(f"{where}: fecha inválida {value!r}")
    try:
        if "T" in value:
            return dt.datetime.fromisoformat(value.replace("Z", "+00:00")).date()
        return dt.date.fromisoformat(value)
    except ValueError:
        raise DataError(f"{where}: fecha inválida {value!r}")


def require_text(value, where):
    """Texto de contrato: el tipo se comprueba antes de normalizar espacios."""
    if not isinstance(value, str) or not value.strip():
        raise DataError(f"{where}: tiene que ser texto no vacío")
    return value.strip()


def git(root, *args):
    # Sin objetos de reemplazo: una configuración local (refs/replace) no puede
    # cambiar el contenido que corresponde a un SHA.
    return subprocess.run(["git", "--no-replace-objects", *args], cwd=root, capture_output=True, check=True).stdout


class Tree:
    """Un extremo auditado: el árbol de trabajo (`rev` None) o un commit de Git. Todo
    lo que el script valida se lee a través de esta clase, con la misma lógica para
    los dos extremos de un rango; así el veredicto de `--range A...B` depende de los
    objetos A y B y no del checkout (revisión de Codex del 2026-12-12, N04)."""

    def __init__(self, root, rev=None):
        self.root, self.rev = root, rev

    def _kind(self, rel):
        out = git(self.root, "ls-tree", "-z", self.rev, "--", rel)
        return out.split(b" ")[1].decode() if out else None

    def read(self, rel):
        """Texto del archivo, o None si no existe en este extremo."""
        rel = Path(rel).as_posix()
        where = f"{rel}" + (f" en {self.rev[:12]}" if self.rev else "")
        if self.rev is None:
            path = self.root / rel
            if not path.exists():
                return None
            data = path.read_bytes()
        else:
            kind = self._kind(rel)
            if kind is None:
                return None
            if kind != "blob":
                raise DataError(f"{where}: no es un archivo")
            data = git(self.root, "cat-file", "blob", f"{self.rev}:{rel}")
        try:
            return data.decode("utf-8")
        except UnicodeDecodeError:
            raise DataError(f"{where}: no es UTF-8")

    def names(self, folder):
        """Nombres de los archivos de una carpeta, ordenados; [] si no existe."""
        folder = Path(folder).as_posix()
        if self.rev is None:
            d = self.root / folder
            return sorted(f.name for f in d.iterdir() if f.is_file()) if d.is_dir() else []
        if self._kind(folder) != "tree":
            return []
        out = git(self.root, "ls-tree", "-z", f"{self.rev}:{folder}")
        entries = (e.split(b"\t", 1) for e in out.split(b"\0") if e)
        return sorted(name.decode("utf-8", "surrogateescape") for meta, name in entries if meta.split(b" ")[1] == b"blob")


def parse_index(text):
    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        raise DataError(f"{TRIGGERS}: JSON inválido ({e})")
    if not isinstance(data, dict) or data.get("schemaVersion") not in (1, 2) or not isinstance(data.get("items"), list):
        raise DataError(f"{TRIGGERS}: se espera schemaVersion 1 o 2 y una lista items")
    return data


def read_index(path):
    return parse_index(path.read_text(encoding="utf-8"))


def registered_decisions(tree):
    """Filas del registro de decisiones del extremo, por ID: {"VCX-Dnnn": texto de la
    fila}. None si el registro no está: sin registro no hay autoridad verificable.
    Que una prórroga nombre una fila existente que menciona el pendiente y la fecha
    nueva se comprueba; que el Owner la haya decidido lo acredita esa fila."""
    text = tree.read(DECISIONS)
    if text is None:
        return None
    rows = {}
    for line in text.splitlines():
        m = re.match(r"^\| *\[?(VCX-D\d{3})\b", line)
        if m:
            rows[m.group(1)] = line
    return rows


HISTORY_FIELDS = {"at": True, "event": True, "evidence": False}  # campo: obligatorio


def validate_history(hist, where):
    """Cada evento de history es un objeto con `at` (fecha) y `event`, y `evidence`
    opcional, todos texto no vacío. `{}` o `null` no son eventos ni evidencia
    (revisión de Codex del 2026-12-12, N05)."""
    if not isinstance(hist, list):
        raise DataError(f"{where}: history debe ser una lista de eventos")
    for n, h in enumerate(hist):
        if not isinstance(h, dict):
            raise DataError(f"{where}: history[{n}] tiene que ser un objeto con at y event, no {json.dumps(h)}")
        extra = sorted(set(h) - set(HISTORY_FIELDS))
        if extra:
            raise DataError(f"{where}: history[{n}] trae campos desconocidos: {', '.join(extra)}")
        for key, required in HISTORY_FIELDS.items():
            if key not in h and not required:
                continue
            if not isinstance(h.get(key), str) or not h[key].strip():
                raise DataError(f"{where}: history[{n}].{key} tiene que ser texto no vacío")
        parse_date(h["at"], f"{where} history[{n}]")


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
    if status == "blocked":
        require_text(it.get("blockedBy"), f"{where}: un pendiente bloqueado nombra qué lo bloquea (blockedBy)")
    if status == "closed":
        require_text(it.get("verification"), f"{where}: un cierre necesita la evidencia de verificación (verification)")
    if "authority" in it and it["authority"] not in AUTHORITIES:
        raise DataError(f"{where}: authority {it['authority']!r} no es {', '.join(AUTHORITIES)}")
    if it.get("authority") == "A1":
        require_text(it.get("authorization"), f"{where}: A1 exige authorization")
    if "severity" in it and it["severity"] not in SEVERITIES:
        raise DataError(f"{where}: severity {it['severity']!r} no es {', '.join(SEVERITIES)}")
    for key in ("fingerprint", "evidenceRevision", "responsible"):
        if key in it:
            require_text(it[key], f"{where}: {key}")
    review = parse_date(it["reviewAt"], where)
    due = parse_date(it["dueAt"], where) if it.get("dueAt") else None
    exts = it.get("extensions", [])
    if not isinstance(exts, list):
        raise DataError(f"{where}: extensions debe ser una lista")
    validate_history(it.get("history", []), where)
    for n, e in enumerate(exts):
        if not isinstance(e, dict) or not all(isinstance(e.get(k), str) and e[k].strip() for k in ("from", "to", "decision")):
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
        "dates": dates, "status": status, "raw": it, "indexed": True,
    }


def validate_index(raw_items, decisions, label=TRIGGERS):
    """Valida el índice completo con la misma normalización para lectura y escritura."""
    items, seen, prints = [], set(), {}
    for n, it in enumerate(raw_items):
        where = f"{label} items[{n}]"
        if not isinstance(it, dict):
            raise DataError(f"{where}: se espera un objeto")
        item = validate_item(it, where, decisions)
        if it["id"] in seen:
            raise DataError(f"{where}: id repetido {it['id']}")
        seen.add(it["id"])
        fp = it.get("fingerprint")
        if fp and item["status"] != "closed":
            normalized = fp.strip()
            if normalized in prints:
                raise DataError(f"{where}: huella repetida con {prints[normalized]}: el mismo evento ya está registrado")
            prints[normalized] = it["id"]
        items.append(item)
    return items


def load_items(tree):
    """Pendientes de un extremo (árbol de trabajo o commit), validados con el registro
    de decisiones del mismo extremo, más las fechas de las evaluaciones de tooling."""
    items = []
    decisions = registered_decisions(tree)
    text = tree.read(TRIGGERS)
    if text is not None:
        data = parse_index(text)
        items.extend(validate_index(data["items"], decisions))
    for name in tree.names(EVALUATIONS):
        if not name.endswith(".evaluation.json"):
            continue
        rel = (EVALUATIONS / name).as_posix()
        try:
            d = json.loads(tree.read(rel))
        except json.JSONDecodeError as e:
            raise DataError(f"{rel}: JSON inválido ({e})")
        if not isinstance(d, dict):
            raise DataError(f"{rel}: se espera un objeto")
        cid = (d.get("candidate") or {}).get("id") or name.split(".")[0]
        status = (d.get("humanDecision") or {}).get("status") or d.get("status") or "sin decisión"
        dates = []
        review = (d.get("humanDecision") or {}).get("reviewAt")
        if review:
            dates.append(("revisión", parse_date(review, rel)))
        if d.get("expiresAt"):
            dates.append(("vencimiento", parse_date(d["expiresAt"], rel)))
        if dates:
            items.append({"id": f"tooling:{cid}", "ref": rel, "title": f"evaluación de {cid} ({status})",
                          "paths": [], "dates": dates, "status": "open",
                          "raw": {"humanDecisionStatus": status}, "indexed": False})
    return items


def resolve_range(root, rng):
    """`A..B` o `A...B` → (base, B) como SHAs de commit. Con `...` la base es la base
    común, como en `git diff A...B`. Sin base común o con una revisión que no existe
    falla: auditar otro objeto en silencio no es una opción. Un lado vacío es HEAD,
    como en Git; la CI pasa SHAs explícitos."""
    sep = "..." if "..." in rng else ".." if ".." in rng else None
    if sep is None:
        raise DataError(f"--range espera A..B o A...B, no {rng!r}")
    ends = []
    for rev in rng.split(sep, 1):
        rev = rev or "HEAD"
        if rev.startswith("-"):
            raise DataError(f"--range: revisión inválida {rev!r}")
        try:
            ends.append(git(root, "rev-parse", "--verify", "--quiet", f"{rev}^{{commit}}").decode().strip())
        except subprocess.CalledProcessError:
            raise DataError(f"--range: {rev!r} no es un commit de este repositorio")
    base, head = ends
    if sep == "...":
        try:
            base = git(root, "merge-base", base, head).decode().strip()
        except subprocess.CalledProcessError:
            raise DataError(f"--range {rng}: sin base común entre los extremos (¿historial incompleto?)")
    return base, head


def changed_paths(root, staged, ends=None):
    # --no-renames: un renombre cuenta la ruta vieja y la nueva, sin depender de diff.renames.
    args = ["--cached"] if staged else list(ends)
    out = git(root, "diff", "--no-renames", "--name-only", "-z", *args)
    return [p for p in out.decode("utf-8", "surrogateescape").split("\0") if p]


def history_problems(base, items):
    """Integridad del índice del extremo auditado respecto de la base (VCX-D058,
    VCX-D087). `base` es un Tree; `items`, los ítems ya validados del extremo.

    - Un pendiente no desaparece: se cierra (status closed con verification).
    - La historia se agrega: los eventos de la base siguen, iguales y en orden.
    - Un cierre no se revierte sin un evento nuevo con evidencia que la base no tenía,
      y, si el ítem lleva evidenceRevision, con una revisión distinta.
    - `dueAt` no cambia sin una prórroga nueva; la primera prórroga nueva parte del
      vencimiento efectivo anterior (`from` = dueAt de la base) y las anteriores no
      se editan. Un pendiente nuevo no trae prórrogas, también cuando la base no
      tiene índice (N06): el primer índice no está exento.
    - Migración desde el esquema 1: sin dueAt en la base, el vencimiento original es
      su reviewAt.
    La base se lee sin exigirle las reglas actuales: es el estado previo, no lo que se
    audita. Ninguna extensión de vencimiento es automática."""
    text = base.read(TRIGGERS)
    before = {}
    if text is not None:
        try:
            old = json.loads(text)
        except json.JSONDecodeError:
            return [f"el índice de la base ({base.rev}) no es JSON válido: no se puede comprobar la historia"]
        if not isinstance(old, dict) or not isinstance(old.get("items"), list):
            return [f"el índice de la base ({base.rev}) no tiene una lista items: no se puede comprobar la historia"]
        before = {it.get("id"): it for it in old["items"] if isinstance(it, dict) and isinstance(it.get("id"), str)}
    return transition_problems(before, items)


def transition_problems(before, items):
    """Aplica el mismo contrato de transición a la CI y al escritor local."""
    as_list = lambda v: v if isinstance(v, list) else []
    now = {item["id"]: item["raw"] for item in items if item.get("indexed")}
    problems = []
    for pid in before:
        if pid not in now:
            problems.append(f"{pid}: desapareció del índice; un pendiente se cierra (status closed y verification), no se borra")
    for pid, raw in now.items():
        prev = before.get(pid)
        exts = raw.get("extensions", [])
        if not prev:
            if exts:
                problems.append(f"{pid}: un pendiente nuevo no trae prórrogas; su vencimiento original es su dueAt")
            continue
        prev_exts = as_list(prev.get("extensions"))
        prev_hist = as_list(prev.get("history"))
        hist = raw.get("history", [])
        if hist[: len(prev_hist)] != prev_hist:
            problems.append(f"{pid}: se editó o se quitó un evento de history; la historia se agrega, no se reescribe")
        elif prev.get("status") == "closed" and raw.get("status", "open") != "closed":
            # Reapertura: evidencia materialmente nueva, no solo una entrada más (N05).
            normalized = lambda value: value.strip() if isinstance(value, str) and value.strip() else None
            known = {normalized(prev[k]) for k in ("evidenceRevision", "verification") if normalized(prev.get(k))}
            known |= {normalized(h.get("evidence")) for h in prev_hist if isinstance(h, dict) and normalized(h.get("evidence"))}
            fresh = [h for h in hist[len(prev_hist):] if normalized(h.get("evidence")) and normalized(h["evidence"]) not in known]
            prev_revision = normalized(prev.get("evidenceRevision"))
            next_revision = normalized(raw.get("evidenceRevision"))
            if not fresh:
                problems.append(f"{pid}: estaba cerrado y se reabrió sin un evento en history con evidencia nueva")
            elif prev_revision and next_revision in (None, prev_revision):
                problems.append(f"{pid}: estaba cerrado con evidenceRevision {prev['evidenceRevision']} y se reabrió sin una revisión de evidencia nueva")
        if exts[: len(prev_exts)] != prev_exts:
            problems.append(f"{pid}: se reescribió una prórroga anterior; las prórrogas se agregan, no se editan")
            continue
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
        if added[0]["from"][:10] != prev_due:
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


SNAP_KEYS = {"title": "título", "decision": "decisión", "origin": "origen", "authorization": "autorización", "paths": "rutas",
             "severity": "severidad", "authority": "autoridad", "action": "recomendación", "blockedBy": "bloqueo",
             "evidenceRevision": "evidencia", "closure": "criterio de cierre", "verification": "verificación", "owner": "dueño",
             "responsible": "responsable", "humanDecisionStatus": "decisión humana"}
LONG_CHANGES = {
    "title": "título actualizado", "decision": "decisión actualizada", "origin": "origen actualizado",
    "authorization": "autorización actualizada", "paths": "rutas actualizadas", "action": "recomendación actualizada",
    "closure": "criterio de cierre actualizado", "verification": "verificación actualizada",
}  # texto largo: se informa que cambió, no el valor
LEGACY_MISSING_KEYS = {"title", "decision", "origin", "authorization", "paths"}


def snapshot(items, today, window):
    """Lo que, si cambia, el Owner tiene que volver a ver. Incluye el estado temporal
    derivado del día de cada fecha (próximo, vence hoy, vencido): un vencimiento
    ocurre sin que el archivo cambie (revisión de Codex del 2026-12-11)."""
    return {it["id"]: {"status": it["status"], "dates": date_states(it, today, window),
                       "history": len(it["raw"].get("history", [])),
                       **{k: it["raw"].get(k) for k in SNAP_KEYS if it["raw"].get(k) is not None}}
            for it in items}


def news(prev, cur, it, legacy=False):
    """Lo que cambió para el Owner entre la marca (`prev`) y ahora (`cur`); [] si nada.
    Estar activo y tener novedades son condiciones distintas: un cierre verificado es
    novedad aunque el ítem ya no esté activo (revisión de Codex del 2026-12-12, N14),
    y un ítem cerrado no reaparece porque sus fechas cambien de estado con el día."""
    if not isinstance(prev, dict):
        return ["nuevo"]
    out, status, old = [], cur["status"], prev.get("status")
    if old != status:
        if status == "closed":
            out.append(f"cerrado con verificación: {cur.get('verification')}")
        elif old == "closed":
            out.append("reabierto")
        else:
            out.append(f"estado: {STATUS_TEXT.get(old, old)} → {STATUS_TEXT[status]}")
    for key, label in SNAP_KEYS.items():
        if legacy and key in LEGACY_MISSING_KEYS and key not in prev:
            continue
        if prev.get(key) == cur.get(key) or (key == "verification" and status == "closed" and old != "closed"):
            continue
        out.append(LONG_CHANGES[key] if key in LONG_CHANGES else f"{label}: {prev.get(key) or '—'} → {cur.get(key) or '—'}")
    old_dates = {d[0]: d[1:] for d in prev.get("dates") or [] if isinstance(d, list) and len(d) == 3}
    exts = it["raw"].get("extensions") or []
    for label, when, state in cur["dates"]:
        was = old_dates.pop(label, None)
        if was is None or was[0] != when:
            ext = f" (prórroga {exts[-1]['decision']})" if label == "vencimiento" and exts and exts[-1]["to"][:10] == when else ""
            out.append(f"{label}: {was[0] if was else '—'} → {when}{ext}")
        elif status != "closed" and was[1] != state:
            out.append(f"{label}: {was[1] or 'sin aviso'} → {state or 'sin aviso'}")
    out += [f"{label}: {was[0]} → —" for label, was in old_dates.items()]
    hist = it["raw"].get("history", [])
    count = prev.get("history") if isinstance(prev.get("history"), int) else 0
    if len(hist) < count:
        out.append(f"historia editada: {count} → {len(hist)} eventos")
    out += [f"evento «{h['event']}» el {h['at']}" + (f" ({h['evidence']})" if h.get("evidence") else "") for h in hist[count:]]
    return out


def digest(items, today, window, seen=None):
    """Lo que el Owner necesita ver primero. Sin `seen`, el estado actual de lo que
    requiere atención. Con `seen` (la marca anterior), cada ítem con novedades una sola
    vez, en el primer grupo que le corresponde y con lo que cambió; un ítem sin
    novedades no se repite. Sin novedades devuelve una línea."""
    snap = snapshot(items, today, window)
    if seen is not None and not (isinstance(seen, dict) and isinstance(seen.get("snapshot"), dict)):
        seen = None  # una marca ilegible muestra el resumen completo, no silencio
    since = seen.get("markedAt", "la última revisión") if seen else None
    before = seen["snapshot"] if seen else {}
    legacy = bool(seen and seen.get("snapshotVersion") != 2)
    changes = {it["id"]: news(before.get(it["id"]), snap[it["id"]], it, legacy) for it in items} if seen else {}
    gone = sorted(set(before) - set(snap))
    if seen and not gone and not any(changes.values()):
        if legacy:
            return ["Crianza: la marca anterior usa un esquema previo; se omitieron diferencias de campos que esa marca no registraba."], snap
        return [f"Crianza: sin novedades desde {since}."], snap

    live = [it for it in items if it["status"] != "closed"]

    def worst(it):
        return worst_state(it, today, window)

    sections = [
        ("Decisiones del Owner", [it for it in live if it["raw"].get("authority") == "A2" and it["status"] in ("open", "resolved") and worst(it) in ("vencido", "vence hoy")]),
        ("Riesgos importantes", [it for it in live if it["raw"].get("severity") == "alta" and it["status"] != "resolved"]),
        ("Bloqueos", [it for it in live if it["status"] == "blocked"]),
        ("Resueltos, pendientes de verificación", [it for it in live if it["status"] == "resolved"]),
        ("Vencidos o que vencen hoy, sin autoridad asignada", [it for it in live if not it["raw"].get("authority") and worst(it) in ("vencido", "vence hoy")]),
    ]
    if seen:
        sections += [("Cierres verificados", [it for it in items if it["status"] == "closed"]),
                     ("Otras novedades", items)]
    lines = ["Crianza: la marca anterior usa un esquema previo; se omitieron diferencias de campos que esa marca no registraba."] if legacy else []
    shown = set()
    for title, group in sections:
        group = [it for it in group if it["id"] not in shown and (not seen or changes[it["id"]])]
        extra = [f"  - {pid}: ya no figura en el índice." for pid in gone] if title == "Otras novedades" else []
        if not group and not extra:
            continue
        lines.append(f"{title}:")
        for it in group:
            shown.add(it["id"])
            raw = it["raw"]
            states = date_states(it, today, window) if it["status"] != "closed" else []
            temporal = [st if len(states) == 1 else f"{label} {st}" for label, _, st in states if st]
            state = " · ".join([STATUS_TEXT[it["status"]], *temporal])
            change = f" Cambios: {'; '.join(changes[it['id']])}." if seen else ""
            action = f" Recomendación: {raw['action']}" if raw.get("action") and it["status"] != "closed" else ""
            lines.append(f"  - {it['id']} ({state}; {it['ref']}): {it['title']}.{change}{action}")
        lines += extra
    return lines or ["Crianza: nada que requiera al Owner."], snap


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
    if not isinstance(finding, dict):
        raise DataError("un hallazgo tiene que ser un objeto JSON")
    lifecycle_fields = {"status", "verification", "history", "extensions", "blockedBy"}
    supplied_lifecycle = sorted(set(finding) & lifecycle_fields)
    if supplied_lifecycle:
        raise DataError(f"un hallazgo nuevo no controla campos de ciclo de vida: {', '.join(supplied_lifecycle)}")
    fingerprint = require_text(finding.get("fingerprint"), "un hallazgo necesita fingerprint: la identidad del evento que lo detectó")
    if "evidenceRevision" in finding:
        finding = {**finding, "evidenceRevision": require_text(finding["evidenceRevision"], "evidenceRevision")}
    fingerprint = fingerprint.strip()
    decisions = registered_decisions(Tree(root))
    validate_index(data["items"], decisions)
    matches = [it for it in data["items"] if isinstance(it.get("fingerprint"), str) and it["fingerprint"].strip() == fingerprint]
    match = next((it for it in matches if it.get("status", "open") != "closed"), matches[0] if matches else None)
    if match and match.get("status", "open") != "closed":
        return "ya registrado", match["id"]
    if match:
        old_revision = match.get("evidenceRevision")
        old_revision = old_revision.strip() if isinstance(old_revision, str) else old_revision
        if finding.get("evidenceRevision") and finding["evidenceRevision"] != old_revision:
            before = json.loads(json.dumps(data))
            match["status"] = "open"
            match["evidenceRevision"] = finding["evidenceRevision"]
            evidence = finding.get("evidence", finding["evidenceRevision"])
            evidence = require_text(evidence, "evidence de la reapertura")
            match.setdefault("history", []).append({"at": str(today), "event": "reabierto", "evidence": evidence.strip()})
            items = validate_index(data["items"], decisions)
            problems = transition_problems({it.get("id"): it for it in before["items"] if isinstance(it, dict) and isinstance(it.get("id"), str)}, items)
            if problems:
                raise DataError("; ".join(problems))
            data["schemaVersion"] = 2
            write_atomic(path, data)
            return "reabierto", match["id"]
        return "cerrado, misma evidencia", match["id"]
    if any(it.get("id") == finding.get("id") for it in data["items"]):
        raise DataError(f"id repetido {finding.get('id')} con otra huella: elegir otro id")
    creation_fields = {"id", "decision", "title", "fingerprint", "evidenceRevision", "evidence", "owner", "responsible",
                       "origin", "authority", "authorization", "severity", "reviewAt", "dueAt", "paths", "action", "closure"}
    item = {key: value for key, value in finding.items() if key in creation_fields}
    item.update(status="open", detectedAt=str(today), fingerprint=fingerprint)
    item.setdefault("reviewAt", item.get("dueAt", str(today)))
    before = {it.get("id"): it for it in data["items"] if isinstance(it, dict) and isinstance(it.get("id"), str)}
    data["items"].append(item)
    items = validate_index(data["items"], decisions)
    problems = transition_problems(before, items)
    if problems:
        raise DataError("; ".join(problems))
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
        ends = resolve_range(root, a.range) if a.range else None
        items = load_items(Tree(root, ends[1] if ends else None))
        problems = history_problems(Tree(root, ends[0]), items) if ends else []
        if problems:
            raise DataError("; ".join(problems))
        if ends and a.github:
            print(f"::notice title=Pendientes: revisión auditada::{ends[1]} contra la base {ends[0]} (objetos de Git, no el checkout)")
    except (DataError, json.JSONDecodeError, OSError, subprocess.CalledProcessError) as e:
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
            write_atomic(a.state, {"snapshotVersion": 2, "today": str(today), "markedAt": str(today), "snapshot": snap})
        return 0

    paths = a.paths if a.paths is not None else (
        changed_paths(root, a.staged, ends) if (a.staged or ends) else [])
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
