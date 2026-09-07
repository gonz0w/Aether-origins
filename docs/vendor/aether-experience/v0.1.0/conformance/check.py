#!/usr/bin/env python3
"""Development-only release integrity and palette checks; no runtime dependency."""
from pathlib import Path
import hashlib, json
root = Path(__file__).resolve().parents[1]
manifest = root / 'SHA256SUMS'
seen = set()
for line in manifest.read_text().splitlines():
    digest, relative = line.split('  ', 1)
    path = Path(relative)
    assert not path.is_absolute() and '..' not in path.parts and relative not in seen
    seen.add(relative)
    assert hashlib.sha256((root / path).read_bytes()).hexdigest() == digest, relative
actual = {str(p.relative_to(root)) for p in root.rglob('*') if p.is_file() and p != manifest and '__pycache__' not in p.parts}
assert actual == seen, ('release inventory differs', actual ^ seen)
def luminance(hex_color):
    rgb = [int(hex_color[i:i+2], 16)/255 for i in (1, 3, 5)]
    linear = [c/12.92 if c <= 0.04045 else ((c+0.055)/1.055)**2.4 for c in rgb]
    return sum(c*w for c,w in zip(linear,(0.2126,0.7152,0.0722)))
for name, tokens in json.loads((root/'palette.json').read_text()).items():
    ratios=[]
    for role, color in tokens.items():
        if role in ('background','surface'): continue
        for background in ('background','surface'):
            a,b=sorted((luminance(color),luminance(tokens[background])))
            ratio=(b+0.05)/(a+0.05)
            assert ratio >= 4.5, (name,role,background,ratio)
            ratios.append(ratio)
    print(f'{name}: all text roles >= 4.5:1; minimum {min(ratios):.2f}:1')
print(f'{len(seen)} release files verified; implementation conformance is separate')
