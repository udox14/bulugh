#!/usr/bin/env python3
"""Pindahkan tokoh dari syarah/tokoh-tambahan/*.json ke syarah/tokoh.json (urut abjad), lalu hapus berkas tambahan.
Jalankan oleh SATU agen saja, setelah semua agen paralel selesai.  python3 gabung_tokoh.py [--cek]"""
import glob, json, os, sys
R = os.path.dirname(os.path.abspath(__file__))
f = os.path.join(R, 'syarah', 'tokoh.json')
T = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
files = sorted(glob.glob(os.path.join(R, 'syarah', 'tokoh-tambahan', '*.json')))
baru, bentrok = 0, []
for g in files:
    for k, v in json.load(open(g, encoding='utf-8')).items():
        if k in T:
            if T[k] != v:
                bentrok.append('%s (%s)' % (k, os.path.basename(g)))
            continue
        T[k] = v; baru += 1
print('tokoh baru: %d dari %d berkas' % (baru, len(files)))
for b in bentrok:
    print('  sudah ada, versi tokoh.json dipertahankan:', b)
if '--cek' in sys.argv:
    sys.exit()
os.makedirs(os.path.dirname(f), exist_ok=True)
json.dump(dict(sorted(T.items(), key=lambda x: x[0].lower().lstrip("'"))), open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for g in files:
    os.remove(g)
print('tokoh.json: %d tokoh' % len(T))
