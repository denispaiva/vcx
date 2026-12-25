"""Genera una vista local de documentación. Requiere Python-Markdown."""
import base64, datetime, json, re, sys
from pathlib import Path
import markdown

here = Path(__file__).resolve().parent
import os, hashlib, tempfile
if markdown.__version__ != "3.11.2" or len(sys.argv)!=2 or sys.argv[1]!="public":
    raise SystemExit("Perfil permitido: public con Markdown 3.11.2")
root = here.parents[1]
def get(path):
    key=str(path.relative_to(root))
    if path.resolve()!=path or key not in pinned or not path.is_file(): raise ValueError(key)
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=pinned[key]: raise ValueError(key)
    return raw
pinned={'docs/vision.md': '43c8e045f9fc24735d035deb6143fc45cc587ed0ebc9ada155a162798dd50854', 'docs/architecture/migration-plan.md': 'dacdeb8b3f3ec6364a740a1dba2b8d71311261daeb4128789ca802ea2a18a6b1', 'docs/architecture/resource-stewardship.md': 'fd12569d2e969024f97c8e54a3b697ffa7726ae381884946fd8e3d4974e53819', 'docs/architecture/capability-observation.md': 'a1b8862a0992b78d9da9af41c1140ae88db63ed49e02994f1234e4149c86525e', 'docs/architecture/capability-migration.md': '1348a16f41948ade244ed780c32ace21fe0d6ff796ea3f20ffdd1ec19b5c4a6c', 'docs/architecture/product-capabilities.md': 'def866f682ba61124c6c82c2e85ac2e9c5fd76d5a1766c1c5840af78624b9692', 'docs/architecture/portfolio-status.md': '1c3ba70ba12e4c02bd4e0eb9e1a331611d30501d5faa6b91733a0f7f2742f522', 'docs/exports/docs-site.template.html': '6a05ebff686067a037f7089e2373b8630cf44d7e8cbafb1772aaf21347c31732', 'assets/vcx/vcx-symbol.png': 'ac3ee8e36c58cd107406b9de83375e2a73c472f7f40e707daaea4f603a90697c', 'assets/vcx/blends-symbol.png': 'cf62503a28a5946d78ff55163b3dc785c6d90c5b28b193589513a91e408f6ebc', 'assets/vcx/brix-symbol.png': '875f7ac5a99197e03a3a3c11d79e68df6a04b19a9e14ebaef7f60b550ede7cce', 'assets/vcx/cellar-symbol.png': 'ad46bf9b0aac0ea7e98182215d1a0b955bb22ca4f56a64a0eefd00b1ff07e353'}
docs = root/'docs'
v,r,m = [get(docs/x).decode('utf8') for x in ['vision.md','architecture/resource-stewardship.md','architecture/migration-plan.md']]
def part(data,start,end=None):
    return data[data.index(start):data.index(end) if end else None].strip()+'\n\n'
def cells(row):
    parts=re.split(r'(?<!\\)\|',row[1:-1])
    if not row.endswith('|') or any(c.count('`')%2 for c in parts):raise ValueError("Escapar separadores internos")
    return [v.replace(r'\|','|') for v in parts]
def table(data):
    return '\n'.join(line for line in data.splitlines() if line.startswith('|'))

tree = part(r,'~/VCF/                                  Raíz','```\n\n**VCF →').strip()
nodes=[]
for line in tree.splitlines():
    match=re.fullmatch(r'([ │├└─]*)(\S+) *(.*)',line)
    nodes.append([len(match[1])//4, match[2],match[3]])
pages=[]
def add(group,key,title,kind,lead,body):
    targets={'capability-migration.md':'capacidades','jerarquía-de-carpetas':'estructura','caso-de-referencia':'PortfolioA',
             'despliegue-guiado-en-otro-equipo-físico':'asistentes','estrategia-de-cicd':'entrega'}
    def local_link(match):
        label,url=match.groups()
        target=targets.get(url.split('#')[-1])
        return f'[{label}](#{target})' if target and key!=target else label
    body=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',local_link,body)
    body=re.sub(r'^###? (?:\d+\. )?', '## ',body,flags=re.M)
    html=markdown.markdown(body,extensions=['tables','sane_lists'])
    pages.append(dict(group=group,id=key,title=title,kind=kind,lead=lead,body=html))

a,b,c,d='Arquitectura','Portfolios','Recursos','Migración'
add(a,'estructura','Estructura de carpetas','Referencia','La raíz de VCF separa el software del marco de los datos de cada cliente. Explorá cómo se organizan los portfolios y sus productos.',
'## Jerarquía propuesta\n\n<div id="tree"></div>\n\n## Producto y datos del cliente\n\n'+part(r,'**VCF →','| Ubicación |')+'## Control y reinstalación\n\n'+part(r,'| Ubicación |','## Portfolios con'))
add(a,'vision','Visión de producto','Concepto','VCF es Vibe Coding Framework, el marco que conecta métodos, herramientas y personas para trabajar con agentes.',part(v,'## Misión'))
names=table(part(r,'## Nombres','Referencias conceptuales'))
other=table(part(m,'### Nombres','## Conductor'))
add(a,'nombres','Nombres y misiones','Referencia','Cada nombre expresa una idea y una responsabilidad dentro del marco.','## Marco y herramientas\n\n'+names+'\n| Conductor | Director que coordina esfuerzos. | Coordinar la revisión y el trabajo de migración. |\n\n## Cliente y productos\n\n'+ '\n'.join(x for x in other.splitlines() if not x.startswith(('| VCF','| Pruina','| Blends','| Brix','| Cellar'))))
catalog=get(docs/'architecture/product-capabilities.md').decode('utf8')
catalog=re.sub(r', referencia `[0-9a-f]{7}`','',catalog)
catalog=re.sub(r' Copia activa `[0-9a-f]{7}` y referencia `[0-9a-f]{7}`\.', '', catalog)
overview,*products=re.split(r'^## (Blends|Brix|Cellar)\n',catalog,flags=re.M)
block=part(overview,'## Cómo se relacionan los productos','## Lectura del catálogo')
overview=overview.replace(block,'')
relations=[]
for raw in table(block).splitlines()[2:]:
    scene,pair,topic,detail,codes=[cell.strip() for cell in cells(raw)]
    relations.append([scene,pair,topic,detail,codes.split()])
add('Capacidades','capacidades','Catálogo de capacidades','Referencia',
    'Elegí un recorrido y seleccioná una conexión para ver cómo colaboran los productos. Las líneas representan relaciones propuestas, sin implicar integraciones automáticas.',
    '## Cómo se relacionan los productos\n\n<div id="relationMap"></div>\n\n## Explorar capacidades\n\n<div id="catalog"></div>\n\n'+overview.split('\n',1)[1])
taxonomy={}
for row in table(overview.split('## Diccionario de filtros')[1]).splitlines()[2:]:
    axis,value,meaning=[x.strip() for x in cells(row)]
    taxonomy.setdefault(axis,{})[value]=meaning
capabilities=[]
classification={}
def fields(block):
    for line in table(block).splitlines()[2:]:
        yield [x.strip().strip('`') for x in cells(line)]
for name,section in zip(products[::2],products[1::2]):
    lead=section.strip().splitlines()[0].replace('`','')
    intro,application=section.split('### Aplicación y fuentes')
    evidence={key:rest for key,*rest in fields(application)}
    for key,title,kind,state,origin,reason in fields(intro):
        action,guard,src,presence,signal=evidence.pop(key)
        kinds=kind.split(' + ')
        if key in classification or not reason or not signal or len(set(kinds))!=len(kinds):
            raise ValueError(key)
        for field,value in [('Producto',name),('Estado',state),('Procedencia',origin),('Presencia',presence)]+[('Tipo',k) for k in kinds]:
            if value not in taxonomy[field]:
                raise ValueError((key,field,value))
        classification[key]=dict(types=kinds,state=state,origin=origin,reason=reason,signal=signal)
        capabilities.append([name,title,kind,action,guard,src,presence,key])
    if evidence:
        raise ValueError(evidence)
    add('Capacidades',name.lower(),name,'Referencia',lead,
        '## Capacidades de '+name+'\n\n<div id="catalog"></div>\n\n## Cómo leer las fichas\n\n'+part(overview,'**Estado indica','## Diccionario')+
        'Las rutas son relativas al repositorio del producto, salvo las que empiezan con `VCF/`. Corte documental del 22 de diciembre de 2026.')
add(b,'clientes','Clientes y portfolios','Concepto','Ejemplo ficticio de un cliente con dos portfolios.',part(r,'## Portfolios con','### Estrategia')+part(r,'### Información','## Despliegue'))
add(b,'entrega','Estrategia de CI/CD','Referencia','Cada cliente decide el alcance de su estrategia de CI/CD y quién puede modificarla.',part(r,'### Estrategia','### Caso').replace('La ubicación del archivo','## Revisión antes de migrar\n\nLa ubicación del archivo'))
add(b,'PortfolioA','Ecosistema PortfolioA','Referencia','Productos ficticios con responsabilidades propias y relaciones que deben verificarse al recuperar el portfolio.',part(r,'### Caso','### Información')+part(m,'## 7.','## 8.'))
status=get(docs/'architecture/portfolio-status.md').decode('utf8')
statusEvents=[[v.strip() for v in cells(raw)] for raw in table(status).splitlines()[2:]]
add(b,'estado','Estado del portfolio','Referencia','Demostración de Cellar con sucesos ficticios. Consultá los cambios y la evolución de cada incidente por portfolio.', '## Historial de comunicaciones\n\n<div id="statusDemo"></div>\n\n'+part(status,'## Criterios','## Sucesos'))
add(b,'asistentes','Instalación y recuperación','Guía','Los asistentes de configuración o wizards deben permitir empezar de cero o recuperar un portfolio en otra máquina.',part(r,'## Despliegue','### Antes').replace('**Prueba de aceptación.**','## Prueba de aceptación\n\n'))
add(c,'pruina','Dominios de Pruina','Concepto','La pruina es la película protectora de la uva. En VCF gobierna los recursos no vinculados a decisiones de IA.',part(r,'## Consumo de la instancia','## Nombres').replace('## Consumo de la instancia', '## Consumo de la instancia\n\n<div id="machinePanel"></div>')+part(r,'## Principio','## Primera política'))
add(c,'almacenamiento','Almacenamiento y purga','Guía','Qué conservar en el disco local, qué versionar en remoto y qué archivar en un medio externo.',part(r,'## Primera política','## Jerarquía')+part(r,'### Cómo decidir','## Encaje'))
add(d,'conductor','Conductor y prioridades','Guía','Antes de cualquier cambio, Conductor coordina el análisis de las capacidades existentes y las dependencias de cada lote.',part(m,'**Decisión de coordinación','## 2. Mapa'))
add(d,'mapa','Mapa de traslado','Referencia','Transición propuesta desde origen/ hacia ~/VCF/. La identidad de cada repositorio se conserva.', '## Origen y destino\n\n'+'\n'.join(x.rsplit('|',2)[0]+'|' for x in table(part(m,'## 2. Mapa','## 3.')).splitlines()).replace('según la sección 3','según la decisión sobre Solera')+'\n\n'+part(m,'## 3.','## 4.'))
add(d,'fases','Fases de migración','Guía','Plan pendiente de aprobación. Cada fase requiere evidencia y una decisión explícita de avance.','## Condiciones para iniciar\n\n'+part(m,'Antes de cambiar el origen','## 7.'))
add(d,'retorno','Retorno y aceptación','Guía','Cómo interrumpir un lote sin perder cambios y cómo comprobar la recuperación.',part(m,'## 8.').replace('[ ]','☐'))
# The editable matrix feeds both the initial backlog and each capability card.
matrix=get(docs/'architecture/capability-migration.md').decode('utf8')
def records(heading,columns):
    block=matrix.split('## '+heading+'\n',1)[1].split('\n## ',1)[0]
    for raw in table(block).splitlines()[2:]:
        values=[x.strip() for x in cells(raw)]
        if len(values)!=columns:
            raise ValueError(raw)
        yield values

links={}
by_name={row[1]:row for row in capabilities}
for key,label,decision,ids,reason in records('Correspondencia de capacidades',5):
    if label not in by_name or key in links or decision not in ('Reutilizar','Adaptar','Construir'):
        raise ValueError(label)
    links[key]=ids.split()
    if by_name[label][7]!=key or decision not in taxonomy['Migración']:
        raise ValueError(key)
    by_name[label].extend([decision,reason])
if not all(len(row)==10 for row in capabilities):
    raise ValueError('Falta una decisión o hay una capacidad duplicada')
initial={}
for uid,phase,title,codes in records('Roadmap y backlog inicial',4):
    refs=codes.split()
    if uid in initial or not refs or refs!=[code for code,ids in links.items() if uid in ids]:
        raise ValueError(uid)
    initial[uid]=dict(uid=uid,p=int(phase[1:]),title=title,mile=uid.startswith('H'),caps=refs)
for uid,role,scope,check in records('Entregables propuestos',4):
    initial[uid].update(role=role,work=scope,check=check,pruina=uid.startswith('R') or uid in ('H11','H31'),status=uid in ('S01','S02','H32'))
if set(initial)|{"VCF-000"}!={uid for ids in links.values() for uid in ids}:
    raise ValueError('Hay vínculos sin destino')
if any(uid.startswith('G') and not row.get('check') for uid,row in initial.items()):
    raise ValueError('Falta un criterio de aceptación')

historyInfo={}
for key,version,date,sha,skill,skillDate,skillSha in records('Revisiones y procedencia',7):
    if key in ('CE09','CE10') and sha=='—':
        historyInfo[key]=dict(version=version,date=date)
        continue
    if not re.fullmatch('[0-9a-f]{40}',sha) or key not in links:
        raise ValueError(key)
    historyInfo[key]=dict(version=version,date=date,sha=sha,skill=skill,skillDate=skillDate,skillSha=skillSha)
for key,origin,custom,url in records('Origen de las skills',4):
    if not url.startswith(('https://github.com/karpathy/llm-council','https://github.com/phuryn/pm-skills/','https://github.com/denispaiva/brix/')):
        raise ValueError(key)
    historyInfo[key].update(origin=origin,custom=custom,upstream=url.split('github.com/')[1].removeprefix('denispaiva/'))
if set(historyInfo)!=set(links):
    raise ValueError('Falta la revisión de una capacidad')
capture=get(docs/'architecture/capability-observation.md').decode('utf8')
add('Capacidades','captura','Captura de uso y acierto','Guía','Diseño en revisión. Observar ejecuciones, entregas y decisiones existentes sin pedir calificaciones al PO.',part(capture,'## Una tarea','## Fuentes de diseño'))
pages.insert(next(i for i,p in enumerate(pages) if p['id']=='clientes'),pages.pop())
owners={c[7]:c[0] for c in capabilities}
pairs=['Blends ↔ Brix','Blends ↔ Cellar','Brix ↔ Cellar']
for scene in {r[0] for r in relations}:
    if sorted(r[1] for r in relations if r[0]==scene)!=sorted(pairs):
        raise ValueError(scene)
for scene,pair,topic,detail,codes in relations:
    if {owners[key] for key in codes}!=set(pair.split(' ↔ ')):
        raise ValueError((scene,pair,codes))
productSymbols=[base64.b64encode(get(root/'assets/vcx'/f'{product}-symbol.png')).decode() for product in ('blends','brix','cellar')]
initialProgram={'schema': 1, 'seq': 0, 'events': [], 'items': {'01': {'title': 'Diagnóstico documental', 'parent': '', 'weight': 0, 'base': 0}, '01.1': {'title': 'Revisar las definiciones', 'parent': '01', 'weight': 1, 'base': 1, 'state': 'pending', 'pct': 0, 'check': 'Definiciones y enlaces verificados.'}}}
if initialProgram!={'schema': 1, 'seq': 0, 'events': [], 'items': {'01': {'title': 'Diagnóstico documental', 'parent': '', 'weight': 0, 'base': 0}, '01.1': {'title': 'Revisar las definiciones', 'parent': '01', 'weight': 1, 'base': 1, 'state': 'pending', 'pct': 0, 'check': 'Definiciones y enlaces verificados.'}}} or len(capabilities)!=36:
    raise ValueError('El sitio público solo admite el plan inicial')
data=json.dumps(dict(initialProgram=initialProgram,statusEvents=statusEvents,relations=relations,productSymbols=productSymbols,taxonomy=taxonomy,classification=classification,historyInfo=historyInfo,initial=initial,capabilities=capabilities,pages=pages,nodes=nodes,tree=tree),ensure_ascii=False).replace('</',r'<\/')
if any(x in data for x in ('denispaiva','/Users/','cb94b7f','487d0e6','~/conductor','github.com/')):raise ValueError('Origen privado')
logo=base64.b64encode(get(root/'assets/vcx/vcx-symbol.png')).decode()
out=here/'docs-site.template.html'
result=get(out).decode('utf8').replace('@@DATA@@',data).replace('@@LOGO@@',logo).replace('@@DATE@@','2026-12-25')
if result.count('<script>')!=1 or result.count('</script>')!=1:raise ValueError('Script')
js=result.split('<script>')[1].split('</script>')[0]
digest=base64.b64encode(hashlib.sha256(js.encode()).digest()).decode()
result=result.replace('@@HASH@@',digest)
if re.search(r'\bteyst\b|tintum|salmanazar|melquisedec|pinot.index|\bhero\b|/Users/|ExtNVMe|vcf-000\.js|-----BEGIN .*PRIVATE KEY',result,re.I):raise ValueError('Privacidad')
folder=Path.cwd()/'public'
if folder.is_relative_to(root) or folder.parent in (Path.home(),Path('/')):
    raise ValueError('Usar una carpeta externa dedicada')
if any(os.path.lexists(p/'.git') or p.name=='.git' or os.path.lexists(p/'HEAD') for p in folder.parents):
    raise ValueError('Construir solo desde una distribución aislada fuera de Git')
if folder.parent.stat().st_uid!=os.getuid() or folder.parent.stat().st_mode & 0o022:
    raise ValueError('Directorio de generación no confiable')
folder.mkdir(mode=0o700,exist_ok=False)
if folder.resolve()!=folder:raise ValueError('Destino')
if (folder/'index.html').exists():raise FileExistsError('Salida existente')
with tempfile.NamedTemporaryFile(dir=folder,delete=True) as f:
    f.write(result.encode('utf8'));f.flush();os.fsync(f.fileno())
    os.link(f.name,folder/'index.html')
print(len(capabilities),len(initial),len(pages),hashlib.sha256(result.encode()).hexdigest())
