# Uso real de brainstorming, writing-plans, brix-llm-council y eas-cli desde el 2026-11-02.
# Solo lectura sobre los transcripts locales de Claude Code y las sesiones de Codex.
# Claude Code: llamadas a la herramienta Skill con esa skill, y comandos Bash que ejecutan eas.
# Codex: llamadas a herramientas que abren el SKILL.md. No cuenta menciones en listados de skills.
import os, re, json, glob
CUT = 1793577600  # 2026-11-02 00:00 UTC
skills = {'brainstorming': re.compile(r'(^|:)brainstorming$'), 'writing-plans': re.compile(r'(^|:)writing-plans$'),
          'brix-llm-council': re.compile(r'llm-council')}
eas = re.compile(r'(^|[;&|\s])(npx\s+)?eas(-cli)?(@[\w.]+)?\s+(build|update|submit)\b')
out = {k: {'claude': set(), 'codex': set()} for k in [*skills, 'eas']}
for f in glob.glob(os.path.expanduser('~/.claude/projects/*/*.jsonl')):
    if os.path.getmtime(f) < CUT: continue
    for line in open(f, errors='ignore'):
        try: e = json.loads(line)
        except Exception: continue
        if (e.get('timestamp') or '9') < '2026-11-02': continue
        for o in (e.get('message') or {}).get('content') or []:
            if not (isinstance(o, dict) and o.get('type') == 'tool_use'): continue
            inp = o.get('input') or {}
            if o.get('name') == 'Skill':
                for k, p in skills.items():
                    if p.search(str(inp.get('skill', ''))): out[k]['claude'].add(f)
            if o.get('name') == 'Bash':
                m = eas.search(str(inp.get('command', '')))
                # Solo comandos que ejecutan eas, no los que lo nombran en un grep o en un texto.
                if m and not re.search(r'\b(grep|rg|echo|printf|cat|sed)\b[^;&|]*\beas\b', str(inp.get('command', ''))):
                    out['eas']['claude'].add(f)
for f in glob.glob(os.path.expanduser('~/.codex/sessions/**/*.jsonl'), recursive=True):
    if os.path.getmtime(f) < CUT: continue
    for line in open(f, errors='ignore'):
        try: e = json.loads(line)
        except Exception: continue
        p = e.get('payload') or {}
        if p.get('type') not in ('function_call', 'local_shell_call', 'custom_tool_call'): continue
        args = str(p.get('arguments') or p.get('action') or p.get('input') or '')
        for k in ('brainstorming', 'writing-plans', 'llm-council'):
            if f'{k}/SKILL.md' in args: out['brix-llm-council' if k == 'llm-council' else k]['codex'].add(f)
        if eas.search(args): out['eas']['codex'].add(f)
print(json.dumps({k: {s: len(v) for s, v in d.items()} for k, d in out.items()}, indent=1))
