#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Read pinned wheels as data and query public PyPI metadata; never install."""
import datetime
from email.parser import BytesParser
import hashlib
import json
from pathlib import Path
import sys
import urllib.error
import urllib.request
import zipfile

ROOT=Path(__file__).resolve().parents[3]
BASE=Path(__file__).resolve().parent
index=1
while (BASE/f'dependencies-{index:02d}').exists(): index+=1
OUT=BASE/f'dependencies-{index:02d}'
OUT.mkdir(mode=0o700)
rows=[]
site=ROOT/'work/tuf-venv/lib/python3.14/site-packages'
for item in json.loads((ROOT/'docs/evidence/or-05/verified-wheels.json').read_text()):
    wheel=ROOT/'work/tuf-wheelhouse'/item['file']
    row=dict(name=item['name'],version=item['version'],wheel=item['file'],sha256=hashlib.sha256(wheel.read_bytes()).hexdigest())
    if row['sha256']!=item['sha256']: raise SystemExit('Wheel identity changed: '+item['file'])
    with zipfile.ZipFile(wheel) as archive:
        metadata=next(n for n in archive.namelist() if n.endswith('.dist-info/METADATA'))
        meta=BytesParser().parsebytes(archive.read(metadata))
        row['requires_python']=meta.get('Requires-Python')
        row['requires_dist']=meta.get_all('Requires-Dist',[])
        row['installed_files_checked']=0
        row['installed_drift']=[]
        for member in archive.infolist():
            if member.is_dir() or member.filename.endswith('/RECORD'): continue
            if member.filename.startswith('/') or '..' in Path(member.filename).parts: raise SystemExit('Unsafe wheel path')
            path=site/member.filename
            if not path.is_file() or path.read_bytes()!=archive.read(member): row['installed_drift'].append(member.filename)
            row['installed_files_checked']+=1
    row['remote']=[]
    urls=[('release',item['index_url']),('provenance',f"https://pypi.org/integrity/{item['name']}/{item['version']}/{item['file']}/provenance")]
    for kind,url in urls:
        receipt=dict(url=url,kind=kind,queried_at=datetime.datetime.now(datetime.timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url,timeout=20) as response:
                raw=response.read(4*1024*1024+1)
                if len(raw)>4*1024*1024: raise ValueError('Response budget exceeded')
                receipt['http_status']=response.status
            (OUT/(item['name']+'-'+kind+'.json')).write_bytes(raw)
            receipt['sha256']=hashlib.sha256(raw).hexdigest()
            data=json.loads(raw)
            if kind=='release':
                selected=next(x for x in data['urls'] if x['filename']==item['file'])
                receipt.update(hash_matches=selected['digests']['sha256']==row['sha256'],yanked=selected['yanked'],vulnerabilities=data.get('vulnerabilities','not-reported'))
            else:
                receipt['publishers']=[b.get('publisher') for b in data.get('attestation_bundles',[])]
                receipt['verification']='not-performed; no provisioned attestation verifier or approved publisher policy'
        except (OSError,ValueError,StopIteration) as error:
            receipt.update(error=str(error),http_status=getattr(error,'code',None))
        row['remote'].append(receipt)
    rows.append(row)
(OUT/'audit.json').write_text(json.dumps(dict(date=datetime.datetime.now(datetime.timezone.utc).isoformat(),rows=rows,scope='Artifact/installed-file identity and public channel observations only; no publisher authentication or complete advisory/build closure'),indent=2)+'\n')
print(OUT)
for row in rows:
 print(row['name'],'installed drift',len(row['installed_drift']),[(r['kind'],r.get('http_status'),r.get('error')) for r in row['remote']])
if any(r['installed_drift'] for r in rows): sys.exit(1)
