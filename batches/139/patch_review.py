"""Check each candidate separately against a supplied upstream checkout."""
from pathlib import Path
import subprocess,sys
root=Path(sys.argv[1]).resolve()
batches=Path(__file__).resolve().parents[1]
for b in '099 103 104 105 106 127 130 132 139'.split():
    for patch in sorted((batches/b).glob('*.patch')):
        # The historical four-pair patch has no context lines.
        extra=['--unidiff-zero'] if patch.name=='546-status.patch' else []
        if extra:
            path=root/patch.read_text().splitlines()[0][6:]
            lines=path.read_text().splitlines()
            assert lines[163:166]==[x[1:] for x in patch.read_text().splitlines()[3:6]]
        subprocess.run(['git','apply','--check',*extra,str(patch)],cwd=root,check=True)
        print(b,patch.name,'applies',*extra)
