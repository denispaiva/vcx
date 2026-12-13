"""Genera docs/exports/tooling-matrix.html desde docs/architecture/tooling-matrix.md.

Herramienta documental opcional: solo usa la biblioteca estándar y git. No es
dependencia de ningún producto. Exige que la matriz no tenga cambios sin commit,
para que la vista cite una revisión identificable, y que cada elemento que la
matriz consume tenga ubicación en la tabla «Dónde vive cada elemento».

Incorpora la decisión, las fechas y el riesgo de cada herramienta desde
docs/tooling/evaluations/; exige que estén commiteadas. Hasta el 2026-11-10
también leía, como segunda fuente, las evaluaciones del precursor; esas quedan en
el precursor archivado (VCX-D063). La vista calcula al abrirse si la revisión
venció y muestra una aprobación vencida como sin admisión. Sin ninguna de las
dos carpetas, la vista se genera igual y avisa que no tiene datos de evaluación.

Uso, desde la raíz de vcx: python3 -I docs/exports/build_tooling_matrix_view.py
"""
import json, os, re, subprocess, sys
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit


MARKDOWN_LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")


def require_clean_revision(root, paths, message):
    """Impide atribuir una revisión commiteada a entradas locales modificadas."""
    dirty = subprocess.run(
        ["git", "-C", str(root), "status", "--porcelain", "--", *(str(path) for path in paths)],
        capture_output=True,
        text=True,
    ).stdout.strip()
    if dirty:
        raise SystemExit(message)


def normalize_evidence_target(target, root, source_dir, output_dir):
    """Devuelve un destino HTTPS o una ruta confinada al repositorio."""
    if not target or any(char.isspace() or ord(char) < 32 for char in target):
        return None
    parsed = urlsplit(target)
    if parsed.scheme:
        if parsed.scheme.lower() == "https" and parsed.netloc:
            return target
        return None
    if parsed.netloc or target.startswith(("/", "\\")) or not parsed.path:
        return None
    candidate = (source_dir / unquote(parsed.path)).resolve()
    try:
        candidate.relative_to(root.resolve())
    except ValueError:
        return None
    relative = Path(os.path.relpath(candidate, output_dir.resolve())).as_posix()
    href = quote(relative, safe="/@:~!$&'()*+,;=-._")
    if parsed.query:
        href += "?" + parsed.query
    if parsed.fragment:
        href += "#" + parsed.fragment
    return href


def extract_evidence_links(value, root, source_dir, output_dir):
    """Extrae enlaces seguros como datos estructurados; la vista no reparsea destinos."""
    links = []
    for match in MARKDOWN_LINK.finditer(value):
        href = normalize_evidence_target(match.group(2), root, source_dir, output_dir)
        if href:
            links.append({"label": match.group(1), "href": href, "external": href.startswith("https://")})
    return links


def collect_evidence_links(value, root, source_dir, output_dir):
    links = []
    if isinstance(value, str):
        links.extend(extract_evidence_links(value, root, source_dir, output_dir))
    elif isinstance(value, list):
        for item in value:
            links.extend(collect_evidence_links(item, root, source_dir, output_dir))
    elif isinstance(value, dict):
        for item in value.values():
            links.extend(collect_evidence_links(item, root, source_dir, output_dir))
    unique = []
    seen = set()
    for link in links:
        identity = (link["label"], link["href"])
        if identity not in seen:
            seen.add(identity)
            unique.append(link)
    return unique


def derive_static_attention(item):
    """Devuelve motivos de atención que no dependen de la fecha de apertura."""
    states = {use["state"] for use in item["uses"]}
    evaluation = item.get("eval", ...)
    resolved_rejection = states == {"Rechazado"}
    reasons = []
    if not resolved_rejection and ("Candidato" in states or (
        isinstance(evaluation, dict)
        and evaluation.get("status") in {"decision_pending", "deferred"}
    )):
        reasons.append("decision")
    if "Brecha" in states:
        reasons.append("coverage")
    if evaluation is None and not resolved_rejection and not item["kind"].startswith("Capacidad"):
        reasons.append("unevaluated")
    return reasons


def main():
    """Genera la vista desde las fuentes commiteadas."""

    root = Path(__file__).resolve().parents[2]
    src = root / "docs/architecture/tooling-matrix.md"
    out = root / "docs/exports/tooling-matrix.html"
    template = root / "docs/exports/tooling-matrix.template.html"
    text = src.read_text()

    rev = subprocess.run(["git", "-C", str(root), "log", "-1", "--format=%h %ad", "--date=short", "--", str(src)],
                         capture_output=True, text=True).stdout.strip()
    require_clean_revision(root, [src], "La matriz tiene cambios sin commit; la vista debe citar una revisión identificable.")
    require_clean_revision(root, [Path(__file__).resolve(), template],
                           "El constructor tiene cambios sin commit; la vista debe citar una revisión identificable.")
    view_rev = subprocess.run(
        ["git", "-C", str(root), "log", "-1", "--format=%h %ad", "--date=short", "--", str(Path(__file__).resolve()), str(template)],
        capture_output=True,
        text=True,
    ).stdout.strip()


    def table(heading):
        section = text.split(f"## {heading}", 1)[1].split("\n## ", 1)[0]
        lines = [l for l in section.splitlines() if l.startswith("| ")][1:]
        return [[x.strip() for x in l.strip().strip("|").split("|")]
                for l in lines if not set(l.replace("|", "").strip()) <= {"-"}]


    ticks = lambda s: re.findall(r"`([^`]+)`", s)
    unregistered = lambda s: (re.match(r"No registrada \((.+)\)", s) or [None, None])[1]

    # Dónde vive: clave → ubicación; la fila sin claves de tipo «Skill o MCP» es la regla general.
    # «Nombre (`clave`)» da a un elemento un nombre visible; sin él, el rótulo es la clave.
    # Una nota que empieza con «Rol: <rol>.» separa el rol que ejerce el elemento.
    homes, default_tool_home = {}, None
    for c in table("Dónde vive cada elemento"):
        home = dict(home=c[2], source=c[3], note=c[4], origin=c[5], own=c[5].startswith("VCX"))
        role = re.match(r"Rol: ([^.]+)\. ?", c[4])
        if role:
            home.update(role=role[1], note=c[4][role.end():])
        named = re.fullmatch(r"(.+?) \(`([^`]+)`\)", c[0])
        if named:
            home["name"] = named[1]
        keys = ticks(c[0])
        if keys:
            for k in keys:
                homes[k] = home
        elif c[1] == "Skill o MCP":
            default_tool_home = home
        else:
            homes[c[0].lower()] = home

    items, loose, missing = {}, [], []


    def item(key, label, kind, home):
        if home is None:
            missing.append(label)
            return None
        if key not in items:
            items[key] = dict(id=label, kind=kind, code=kind != "Capacidad no registrada", uses=[], **home)
            items[key].setdefault("name", label)
        return items[key]


    for c in table("Matriz"):
        product, _, phase = c[0].partition(" · ")
        tools = ticks(c[3].split("(")[0]) if c[3] != "—" else []
        states = [s.strip().capitalize() for s in c[5].split(";")]
        if len(states) != len(tools):
            states = [states[0]] * max(len(tools), 1)
        kinds = c[4].split(", ")
        if len(kinds) != len(tools):
            kinds = [c[4]] * len(tools)
        use = dict(product=product, phase=phase, need=c[2], cap=c[1], tool=c[3], note=c[6])
        touched = False
        for t, s, k in zip(tools, states, kinds):
            it = item("t:" + t, t, k, homes.get(t, default_tool_home))
            if it:
                it["uses"].append(dict(use, state=s)); touched = True
        caps = ticks(c[1]) or ([unregistered(c[1])] if unregistered(c[1]) else [])
        for k in caps:
            label_kind = "Capacidad" if ticks(c[1]) else "Capacidad no registrada"
            label = k if ticks(c[1]) else k[0].upper() + k[1:]
            it = item("c:" + k, label, label_kind, homes.get(k) or homes.get(k.lower()))
            if it:
                it["uses"].append(dict(use, state=states[0])); touched = True
        if not touched:
            loose.append(dict(use, state=states[0]))

    replacements = []
    for c in table("Reemplazos"):
        old, new = (ticks(c[1]) or [c[1]])[0], (ticks(c[2]) or [c[2]])[0]
        if "t:" + old not in items or "t:" + new not in items:
            sys.exit(f"Reemplazo sin uso en la matriz: {old} → {new}")
        items["t:" + old]["replacedBy"] = new
        items["t:" + new]["replaces"] = old
        replacements.append(dict(cap=(ticks(c[0]) or [c[0]])[0], old=old, new=new, reason=c[3], date=c[4], status=c[5]))

    if missing:
        sys.exit("Sin ubicación en «Dónde vive cada elemento»: " + ", ".join(sorted(set(missing))))

    # Fuente de evaluación: solo las de VCX (VCX-D035; el precursor se archiva, VCX-D063).
    eval_dirs = [("vcx", root / "docs/tooling/evaluations")]
    eval_dirs = [(name, d) for name, d in eval_dirs if d.is_dir()]
    if any(name == "vcx" for name, _ in eval_dirs) and subprocess.run(
            ["git", "-C", str(root), "status", "--porcelain", "--", str(root / "docs/tooling/evaluations")],
            capture_output=True, text=True).stdout.strip():
        sys.exit("Las evaluaciones de docs/tooling tienen cambios sin commit; la vista debe citar una revisión identificable.")
    evals_revs = {name: subprocess.run(["git", "-C", str(d), "log", "-1", "--format=%h %ad", "--date=short", "--", "."],
                                       capture_output=True, text=True).stdout.strip() or "sin revisión"
                  for name, d in eval_dirs}
    if eval_dirs:
        for it in items.values():
            if it["kind"].startswith("Capacidad"):
                continue
            found = [(name, d / f"{it['id']}.evaluation.json") for name, d in eval_dirs]
            found = [(name, f) for name, f in found if f.exists()]
            if not found:
                it["eval"] = None
                continue
            source, f = found[0]
            e = json.loads(f.read_text())
            decision = (e.get("humanDecision") or {})
            it["eval"] = dict(status=decision.get("status") or e.get("status"), decidedAt=(decision.get("decidedAt") or "")[:10],
                              expiresAt=(e.get("expiresAt") or "")[:10], reviewAt=(decision.get("reviewAt") or "")[:10], score=round(e.get("overallScore") or 0, 1),
                              risk=e.get("riskLevel"), confidence=e.get("confidence"),
                              source=source, shadows=len(found) > 1)

    for it in items.values():
        it["attention"] = derive_static_attention(it)
        it["evidence"] = collect_evidence_links(it, root, src.parent, out.parent)
    for replacement in replacements:
        replacement["evidence"] = collect_evidence_links(replacement, root, src.parent, out.parent)

    payload = dict(items=list(items.values()), loose=loose, replacements=replacements, rev=rev,
                   viewRev=view_rev, evalsRev=evals_revs.get("precursor"), vcxEvalsRev=evals_revs.get("vcx"))
    data = json.dumps(payload, ensure_ascii=False)
    tpl = template.read_text()
    out.write_text(tpl.replace("/*DATA*/null", data))
    print(f"{len(items)} elementos, {len(loose)} necesidades sin elemento → {out} (fuente {rev}; evaluaciones "
          f"{', '.join(f'{n} {r}' for n, r in evals_revs.items()) or 'no disponibles'})")


if __name__ == "__main__":
    main()
