"""Run with the lean/ directory of the pinned Renneson project.
Static source check. Does not replace elaboration or kernel checking.
"""
import sys,re,hashlib
from pathlib import Path
root=Path(sys.argv[1])
seen={}
visiting=set()
def visit(name):
    if name in seen:return
    assert name not in visiting,name
    visiting.add(name)
    data=(root/(name.replace('.','/')+'.lean')).read_bytes()
    s=data.decode('utf-8')
    children=[]
    for dep in re.findall(r"^(?:public )?import +([A-Za-z0-9_'.]+)",s,re.M):
        if dep.split('.')[0] in ('Mathlib','Std','Lean','Init','Batteries','Aesop','Qq'):continue
        visit(dep)
        children.append(dep)
    flags=re.findall(r'\b(?:sorry|admit|native_decide|axiom|unsafe|implemented_by)\b',s)
    seen[name]=(hashlib.sha256(data).hexdigest(),children,flags)
    visiting.remove(name)
visit('Fonollosa')
print('module,sha256,local_imports,lexical_matches')
for name,(digest,children,flags) in sorted(seen.items()):
    print(name,digest,' '.join(children),' '.join(flags),sep=',')
