#!/usr/bin/env python3
"""Pack files for the GitHub web-upload step.  Usage: python3 tools/pack.py <file> [<file> ...]  (paths relative to the repo root)
Writes /tmp/wtb-pack.csv and prints its sha256 (for a Google Drive create_file file reference)."""
import base64, hashlib, io, os, sys, tarfile
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:gz', format=tarfile.USTAR_FORMAT) as t:
    for f in sys.argv[1:]: t.add(os.path.join(R, f), arcname=f)
b = base64.urlsafe_b64encode(buf.getvalue()).decode()
open('/tmp/wtb-pack.csv', 'w').write('x\n' + '\n'.join(b[i:i + 30000] for i in range(0, len(b), 30000)) + '\n')
print('/tmp/wtb-pack.csv', len(b), 'sha256', hashlib.sha256(open('/tmp/wtb-pack.csv', 'rb').read()).hexdigest())
