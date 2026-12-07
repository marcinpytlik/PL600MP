from pathlib import Path
from urllib.parse import unquote
import re
import sys
root = Path(__file__).resolve().parents[1]
errors = []
for n in range(1, 12):
    for name in ('README.md', 'INSTRUCTOR-NOTES.md'):
        p = root / 'Solutions' / f'Exercise{n:02d}' / name
        if not p.is_file(): errors.append(f'Missing: {p.relative_to(root)}')
for p in root.rglob('*.md'):
    if '.git' in p.parts: continue
    body = p.read_text(encoding='utf-8-sig')
    for target in re.findall(r'!?\[[^\]\n]*\]\(([^\s)]+)\)', body):
        if target.startswith(('https://','http://','mailto:','#')): continue
        path = unquote(target.split('#', 1)[0])
        if not path: continue
        q = root / path.lstrip('/') if path.startswith('/') else p.parent / path
        if not q.exists(): errors.append(f'{p.relative_to(root)}: broken local link {target}')
if errors:
    print('\n'.join(errors)); sys.exit(1)
print('PASS: exercise coverage and simple local Markdown links')

