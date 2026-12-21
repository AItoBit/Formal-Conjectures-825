"""Check source bytes in two pinned external checkouts, independently of CI."""
from pathlib import Path
import csv, hashlib, re, sys
roots=dict(zip(('801','803'),map(Path,sys.argv[1:]),strict=True))
rows=list(csv.DictReader(Path(__file__).with_name('external-modules.csv').open()))
for tag,root in roots.items():
    expected={r['path']:r for r in rows if r['id']==tag}
    seen=set()
    todo=['Solution.lean']
    while todo:
        path=todo.pop()
        if path in seen:continue
        seen.add(path)
        data=(root/path).read_bytes()
        digest=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
        assert digest==expected[path]['git_blob'],path
        lines=data.decode().split('\n')
        assert len(lines)==int(expected[path]['split_line_count'])
        for line in lines:
            assert not re.search(r'\b(sorry|admit|native_decide|axiom|unsafe|sorryAx)\b',line),line
            m=re.match(r'^(?:public |meta |private )*import +([\w.]+)',line)
            if m and m[1].split('.')[0] not in ('Mathlib','Batteries','Lean','Std','Aesop','Init'):
                todo.append(m[1].replace('.','/')+'.lean')
    assert seen==set(expected)
    print(tag,len(seen),'project source files checked')
