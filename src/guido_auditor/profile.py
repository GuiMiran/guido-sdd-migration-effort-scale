"""Experimental SPECTRA Markdown + JUnit profile. Never assigns a maturity level."""
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

VERSION = 'sdd-signals/1'

def digest(data):
    return hashlib.sha256(data).hexdigest()

def inventory(pattern, text):
    ids = re.findall(pattern, text, re.M)
    if not ids or len(ids) != len(set(ids)):
        raise ValueError('Missing or duplicate definitions: '+pattern)
    return set(ids)

def metric(all_ids, good, failed=(), skipped=()):
    failed, skipped = set(failed), set(skipped)-set(failed)
    good = set(good)-failed-skipped
    return dict(total=len(all_ids), measured=len(good), percent=round(100*len(good)/len(all_ids),2),
                supported=sorted(good), failed=sorted(failed), skipped=sorted(skipped),
                unknown=sorted(all_ids-good-failed-skipped))

def assess(layers, xml, revision):
    if not re.fullmatch('[a-f0-9]{40}',revision):
        raise ValueError('Full source SHA required')
    br = inventory(r'^- (BR-\d+):',layers[0])
    inv = inventory(r'^- (INV-\d+):',layers[1])
    ac = inventory(r'^### (AC-\d+):',layers[2])
    refs, structured, links = set(), set(), {}
    for block in re.split(r'(?m)^### (?=AC-\d+:)',layers[2])[1:]:
        key = block.split(':',1)[0]
        links[key] = set(re.findall(r'\b(?:BR|INV)-\d+\b',block))
        if links[key]-(br|inv):
            raise ValueError('Undefined rule in '+key)
        refs.update(links[key]&br)
        if all(re.search(r'(?mi)^- (?:\*\*)?(?:'+word+r')\b',block)
               for word in ('Dado|Given','Cuando|When','Entonces|Then')):
            structured.add(key)
    states = {'pass':set(),'fail':set(),'skip':set()}
    evidence = []
    for case in ET.fromstring(xml).iter('testcase'):
        name = case.get('name','')
        tags = set(re.findall(r'\b(?:AC|INV)-\d+\b',name))
        if not tags:
            continue
        if tags-(ac|inv) or not tags&ac:
            raise ValueError('Unresolved test reference '+name)
        if (tags&inv)-set.union(*(links[k] for k in tags&ac)):
            raise ValueError('Invariant outside criterion '+name)
        status = ('fail' if any(case.find(k) is not None for k in ('failure','error'))
                  else 'skip' if case.find('skipped') is not None else 'pass')
        states[status].update(tags)
        evidence.append(dict(test=name,status=status,ids=sorted(tags)))
    def executed(ids):
        return metric(ids,states['pass']&ids,states['fail']&ids,states['skip']&ids)
    return dict(version=VERSION,revision=revision,scope_sha256=digest(json.dumps(layers).encode()),
                junit_sha256=digest(xml),evidence=evidence,organizational_level=None,
                dimensions={'Reglas citadas en criterios':metric(br,refs),
                            'Criterios con estructura Dado/Cuando/Entonces':metric(ac,structured),
                            'Criterios con pruebas vinculadas':executed(ac),
                            'Invariantes con prueba explícita':executed(inv),
                            'Extracción del dominio':'NOT_ASSESSED',
                            'Reconstrucción independiente':'NOT_TESTED'})

def render(r):
    rows=['# Perfil SDD experimental','',r['version']+' · '+r['revision'],'',
          '| Señal | Resultado | Sin respaldo positivo |','|---|---|---|']
    actions=[]
    for label,m in r['dimensions'].items():
        if isinstance(m,str):
            rows.append(f'| {label} | {m} | Requiere evaluación independiente |')
            continue
        gaps=[]
        for key,title in [('failed','Fallo'),('skipped','Omitida'),('unknown','Sin evidencia')]:
            if m[key]:
                gaps.append(title+' '+', '.join(m[key]))
                actions.append(label+' · '+gaps[-1])
        rows.append(f"| {label} | {m['measured']}/{m['total']} ({m['percent']} %) | "+' · '.join(gaps)+' |')
    return '\n'.join(rows+['','Los enlaces y la estructura son señales parciales. Revisar las aserciones, la interfaz y las obligaciones ausentes antes de declarar conformidad. Sin nota global ni nivel organizativo.','','## Pendientes','']+['- '+x for x in actions]+['- Revisar decisiones de dominio con otra persona.','- Ejecutar una reconstrucción aislada con casos reservados.','','## Pruebas vinculadas','']+['- '+e['status']+' · '+e['test'] for e in r['evidence']])+ '\n'

def write(root,junit,revision,out):
    paths=['03-business-rules.md','04-invariants.md','11-acceptance-criteria.md']
    r=assess([(Path(root)/'.spectra'/p).read_text(encoding='utf8') for p in paths],Path(junit).read_bytes(),revision)
    out=Path(out)
    out.mkdir(parents=True,exist_ok=True)
    (out/'profile.json').write_text(json.dumps(r,indent=2,ensure_ascii=False),encoding='utf8')
    (out/'profile.md').write_text(render(r),encoding='utf8')
    return r
