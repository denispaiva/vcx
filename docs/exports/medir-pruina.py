"""Propuesta macOS, solo por invocación autorizada. Salida privada JSON."""
from pathlib import Path
import datetime, hashlib, json, os, subprocess, sys, tempfile

def run(*args):
    try:
        return subprocess.run(args, capture_output=True, text=True, errors='replace',
                              env={'LC_ALL':'C','PATH':'/usr/bin:/bin'}, timeout=15, check=True).stdout
    except (OSError, subprocess.SubprocessError):
        return None

def sample(root):
    disk = run('/usr/bin/du','-skx',str(root))
    mem = run('/usr/sbin/sysctl','-n','hw.memsize','hw.logicalcpu')
    dirs = run('/usr/sbin/lsof','-nP','-a','-u',str(os.getuid()),'-d','cwd','-Fpn')
    ps = run('/bin/ps','-axo','pid=,pcpu=,rss=')
    volume = os.statvfs(root)
    result = dict(schema=1,time=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        disk=None,capacity=volume.f_blocks*volume.f_frsize,free=volume.f_bavail*volume.f_frsize,
        ram=None,cores=None,count=None,cpu=None,rss=None)
    if disk and disk.split()[0].isdigit(): result['disk']=int(disk.split()[0])*1024
    if mem and len(mem.split())==2 and all(x.isdigit() and int(x)>0 for x in mem.split()):
        result['ram'],result['cores']=map(int,mem.split())
    if dirs and ps and result['cores']:
        selected=set()
        pid=None
        for line in dirs.splitlines():
            if line.startswith('p'): pid=int(line[1:]) if line[1:].isdigit() else None
            elif line.startswith('n') and pid and pid!=os.getpid() and Path(line[1:]).is_relative_to(root):
                selected.add(pid)
        try:
            rows=[r for line in ps.splitlines() if len(r:=line.split())==3 and int(r[0]) in selected]
            if len(rows)==len(selected):
                cpu=round(sum(float(r[1]) for r in rows)/result['cores'],3)
                rss=sum(int(r[2])*1024 for r in rows)
                result.update(count=len(rows),cpu=cpu,rss=rss)
        except ValueError: pass
    result['partial']=None in result.values()
    return result

def main(root,html,digest,out):
    root,html,out=map(Path,(root,html,out))
    if sys.platform!='darwin' or any(p.resolve()!=p for p in (root,html,out)):raise ValueError('Solo rutas absolutas sin enlaces en macOS')
    if not root.is_dir() or root in (Path('/'),Path.home()) or out.is_relative_to(root):raise ValueError('Raíz')
    if not html.is_file() or html.stat().st_size>20000000:raise ValueError('Entrada')
    raw=html.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=digest or raw.count(b'const machineSample=null;')!=1:raise ValueError('Plantilla')
    folder=out.parent
    if out.suffix!='.json' or out.exists() or folder.stat().st_uid!=os.getuid() or folder.stat().st_mode&0o077:raise ValueError('Salida privada')
    if any(os.path.lexists(p/'.git') or p.name in ('public','.git') or (p/'HEAD').exists() for p in out.parents):raise ValueError('Destino excluido')
    data=sample(root)
    with tempfile.NamedTemporaryFile(dir=folder) as f:
        f.write(json.dumps(data,allow_nan=False).encode());f.flush();os.fsync(f.fileno())
        os.link(f.name,out)

if __name__=='__main__':main(*sys.argv[1:])
