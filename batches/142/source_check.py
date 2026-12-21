"""Run from any directory with two checkout roots as arguments, pinned and live."""
import sys
import csv,hashlib,re
from pathlib import Path
project=Path(__file__).resolve().parents[2]
pinned,live=map(Path,sys.argv[1:])
for r in list(csv.DictReader(open(project/'index.csv')))[:]:
    if int(r['id']) not in [799, 800, 801, 802, 803]: continue
    k,ln=r['source'].split('91804c04e56b45f7b1a8c398737b9df77a3118d8/')[1].split('#')
    a,b=[(folder/k).read_bytes().decode() for folder in (pinned,live)]
    bs=a.encode()
    assert hashlib.sha1(f'blob {len(bs)}\0'.encode()+bs).hexdigest()==r['git_blob'],k
    l,h=map(int,re.findall('[0-9]+',ln))
    clean=lambda t:' '.join(t.split())
    sig=clean('\n'.join(a.splitlines()[l-1:h]).split(':=')[0])
    assert sig in clean(b),k
    assert sig in clean(Path(project,r['record']).read_text()),r['id']
    print(r['id'],k,ln,'pinned blob, catalog and live header agree')
    if r['id']=='801':
        local=Path(__file__).with_name('Transport.lean').read_text()
        for name in ['IsChord', 'Crosses', 'IsTriangulation']:
            start='def '+name+' '
            decl=lambda z:clean(z.split(start)[1].split('\n\n')[0].split('\ndef ')[0])
            assert decl(a)==decl(b)==decl(local),name
        suffix=sig[sig.index('(𝒯 :'):]
        assert clean(local.split('(𝒯 :',1)[1].split(':= by')[0])==clean(suffix[4:])
        assert 'theorem transport (n : ℕ) (hn : 4 ≤ n)' in local
        print('801 predicate bodies and raw family part of conditional bound match')
    if r['id']=='803':
        local=Path(__file__).with_name('ChanBound.lean').read_text()
        assert sig==clean('theorem '+local.split('theorem ')[1].split(':= by')[0])
        print('803 adapter signature matches exactly after whitespace normalization')
