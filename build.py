#!/usr/bin/env python3
"""Validasi + gabung data.json & syarah/ -> dist/Bulughul-Maram-*.html + perbarui PROGRES.md.

  python3 build.py          -> bangun semua 4 jilid
  python3 build.py 1        -> bangun jilid yang memuat Bab 1 saja
  python3 build.py --cek    -> validasi tanpa menulis HTML
"""
import copy, datetime, glob, json, os, re, sys
import alat
from cek_mutu import UNIT_FIELDS, BAB_FIELDS, BUKU_FIELDS, tag_balance

HTML_FIELDS = ('mt', 'tr', 'st', 'mf', 'sb', 'ex', 'hk', 'is', 'nt')


def jload(f, errors, name):
    try:
        return json.load(open(f, encoding='utf-8'))
    except Exception as e:
        errors.append(f'{name}: JSON rusak ({e})')
        return None


def merge(J):
    errors, warns, done_units = [], [], []
    KB, BB = J['KITAB'], J['BAB']
    U = {u['id']: (b, u) for b in BB for u in b['u']}

    BK = jload(alat.P('syarah', 'buku.json'), errors, 'buku.json') if os.path.exists(alat.P('syarah', 'buku.json')) else {}
    TK = jload(alat.P('syarah', 'tokoh.json'), errors, 'tokoh.json') if os.path.exists(alat.P('syarah', 'tokoh.json')) else {}
    for g in sorted(glob.glob(alat.P('syarah', 'tokoh-tambahan', '*.json'))):
        X = jload(g, errors, 'tokoh-tambahan/' + os.path.basename(g)) or {}
        if TK is not None:
            for k, v in X.items():
                TK.setdefault(k, v)

    # Pasang tier terkunci ke tiap hadits (untuk statistik internal, tidak ditampilkan ke pembaca)
    tiers = alat.tiers()
    for b in BB:
        for u in b['u']:
            if u['t'] == 'h':
                u['tier'] = tiers.get(u['id'], 'B')

    for d in sorted(glob.glob(alat.P('syarah', '[0-9][0-9][0-9]'))):
        bn = int(os.path.basename(d))
        if bn >= len(BB):
            errors.append(f'syarah/{bn:03d}: bab tidak ada'); continue
        b = BB[bn]
        bf = os.path.join(d, 'bab.json')
        if os.path.exists(bf):
            S = jload(bf, errors, f'{bn:03d}/bab.json')
            if S is not None:
                if S.get('bn') != bn:
                    errors.append(f'{bn:03d}/bab.json: "bn" harus {bn}')
                for fk in S:
                    if fk not in BAB_FIELDS:
                        errors.append(f'{bn:03d}/bab.json: field tidak dikenal "{fk}"')
                for fk in ('intro', 'pohon', 'ks'):
                    if S.get(fk):
                        e = tag_balance(S[fk])
                        if e:
                            errors.append(f'{bn:03d}/bab.json {fk}: {"; ".join(e)}')
                        b[fk] = S[fk]
                if S.get('id'):
                    b['id'] = S['id']

        for f in sorted(glob.glob(os.path.join(d, '*.json'))):
            base = os.path.basename(f)
            if base == 'bab.json':
                continue
            uid = base[:-5]
            name = f'{bn:03d}/{base}'
            S = jload(f, errors, name)
            if S is None:
                continue
            if uid not in U or U[uid][0] is not b:
                errors.append(f'{name}: unit {uid} tidak ada di Bab {bn}'); continue
            if S.get('id') != uid:
                errors.append(f'{name}: "id" harus "{uid}"'); continue
            u = U[uid][1]
            bad = False
            for fk, v in S.items():
                if fk not in UNIT_FIELDS:
                    errors.append(f'{name}: field tidak dikenal "{fk}"'); bad = True; continue
                if fk in HTML_FIELDS and isinstance(v, str):
                    e = tag_balance(v)
                    if e:
                        errors.append(f'{name} {fk}: {"; ".join(e)}'); bad = True
            if bad:
                continue
            if S.get('mt'):
                fn_o = re.findall(r'<sup\s+class="fn">\d+</sup>', u['mt'])
                fn_n = re.findall(r'<sup\s+class="fn">\d+</sup>', S['mt'])
                if fn_o != fn_n:
                    errors.append(f'{name} mt: penanda catatan kaki berubah'); continue
            for fk, v in S.items():
                if fk in ('id', 'catatan'):
                    continue
                u[fk] = v
            if not S.get('tr'):
                warns.append(f'{name}: belum ada terjemah (tr)')
            done_units.append(uid)

    return errors, warns, done_units, BK or {}, TK or {}


def stats(BB):
    H = [u for b in BB if b['bn'] > 0 for u in b['u']]
    return {
        'hadits': len(H),
        'terjemah': sum(1 for u in H if u.get('tr')),
        'syarah': sum(1 for u in H if u.get('ex')),
        'tier_done': {t: sum(1 for u in H if u.get('ex') and u.get('tier') == t) for t in ('A', 'B', 'C')},
        'bab_json': sorted(b['bn'] for b in BB if b.get('intro')),
    }


def js(o):
    return json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


def slim(b):
    b = copy.deepcopy(b)
    for u in b['u']:
        for k in ('len', 'cab', 'tier'):
            u.pop(k, None)
    return b


def render(J, sub_babs, BK, TK, jilid_nama):
    tpl = open(alat.P('template.html'), encoding='utf-8').read()
    style = open(alat.P('style.css'), encoding='utf-8').read()
    bn_set = {b['bn'] for b in sub_babs}
    sub_kitabs = []
    for k in J['KITAB']:
        bs = [bn for bn in k['babs'] if bn in bn_set]
        if bs:
            k2 = dict(k); k2['babs'] = bs
            sub_kitabs.append(k2)
    payload_str = js(sub_babs) + js(BK)
    used = set(re.findall(r'data-t=\\?"([^"\\]+)', payload_str))
    out = (
        tpl.replace('{{STYLE}}', style)
        .replace('{{KITAB}}', js(sub_kitabs))
        .replace('{{BAB}}', js([slim(b) for b in sub_babs]))
        .replace('{{BUKU}}', js(BK))
        .replace('{{TOKOH}}', js({k: v for k, v in TK.items() if k in used}))
    )
    out = out.replace('<title>Bulughul Maram</title>', f'<title>Bulughul Maram · {jilid_nama}</title>', 1)
    out = out.replace('<p class="brand-lat">Bulughul Maram</p>', f'<p class="brand-lat">Bulughul Maram · {jilid_nama}</p>', 1)
    return out


def update_progres(st, done_units):
    f = alat.P('PROGRES.md')
    if not os.path.exists(f):
        return
    t = open(f, encoding='utf-8').read()
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).strftime('%Y-%m-%d %H:%M WIB')
    U = alat.units()
    per = {}
    for uid in done_units:
        if uid in U:
            per.setdefault(U[uid][0]['bn'], []).append(uid)
    lines = ', '.join(f'B{bn:03d}: {len(v)}' for bn, v in sorted(per.items())) or '(belum ada)'
    td = st['tier_done']
    block = (
        f'<!-- OTOMATIS:MULAI -->\n_Diperbarui build.py, {now}_\n\n'
        f'- Hadits berterjemah: **{st["terjemah"]} / {st["hadits"]}** · bersyarah: **{st["syarah"]}** '
        f'(Tier A: {td["A"]}, B: {td["B"]}, C: {td["C"]})\n'
        f'- `bab.json` selesai: {", ".join(f"B{x:03d}" for x in st["bab_json"]) or "-"}\n'
        f'- Rincian per bab: {lines}\n<!-- OTOMATIS:SELESAI -->'
    )
    t = re.sub(r'<!-- OTOMATIS:MULAI -->.*?<!-- OTOMATIS:SELESAI -->', block, t, flags=re.S)
    open(f, 'w', encoding='utf-8').write(t)


def main():
    cek = '--cek' in sys.argv
    only = [int(a) for a in sys.argv[1:] if a.isdigit()]
    J = json.load(open(alat.P('data.json'), encoding='utf-8'))
    errors, warns, done_units, BK, TK = merge(J)
    st = stats(J['BAB'])
    for w in warns[:20]:
        print('PERINGATAN', w)
    if len(warns) > 20:
        print(f'PERINGATAN … dan {len(warns) - 20} lainnya')
    for e in errors:
        print('GALAT', e)
    print('Ringkasan:', json.dumps(st, ensure_ascii=False))
    if errors:
        print('Build dibatalkan: perbaiki galat di atas.')
        sys.exit(1)
    if cek:
        print('Cek OK.')
        return
    os.makedirs(alat.P('dist'), exist_ok=True)
    for j in json.load(open(alat.P('jilid.json'), encoding='utf-8')):
        if only and not any(j['dari'] <= n <= j['sampai'] for n in only):
            continue
        sub = [b for b in J['BAB'] if j['dari'] <= b['bn'] <= j['sampai']]
        html = render(J, sub, BK, TK, j['nama'])
        open(alat.P('dist', j['file']), 'w', encoding='utf-8').write(html)
        mb = len(html.encode('utf-8')) / 1e6
        warn = '  <-- MENDEKATI 10 MB: pertimbangkan pecah jilid' if mb > 9 else ''
        print(f'Tulis dist/{j["file"]}  {mb:.2f} MB{warn}')
    update_progres(st, done_units)


if __name__ == '__main__':
    main()
