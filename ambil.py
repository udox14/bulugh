#!/usr/bin/env python3
"""Tampilkan bahan kerja satu bab atau satu hadits Bulughul Maram (tanpa perlu membaca data.json / sumber/*.txt utuh).

  python3 ambil.py --daftar             -> daftar 17 kitab & 108 bab beserta status progres
  python3 ambil.py 1                    -> peta Bab 1: daftar hadits, tier terkunci, derajat, halaman Subulus Salam
  python3 ambil.py h1                   -> matan, catatan kaki al-Fahl, tier, dan info Subul hadits h1
  python3 ambil.py h1 --subul           -> tampilkan syarah Subulus Salam untuk hadits h1 (dari subul-index.json)
  python3 ambil.py h1 --html            -> tampilkan HTML mentah matan (bila menyusun harakat Opsi B di field mt)
  python3 ambil.py m0                   -> tampilkan Muqaddimah Ibnu Hajar
"""
import glob, json, os, re, signal, sys
if hasattr(signal, 'SIGPIPE'):
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)
import alat


def done_set():
    s = set()
    for f in glob.glob(alat.P('syarah', '[0-9][0-9][0-9]', '*.json')):
        b = os.path.basename(f)
        if b != 'bab.json':
            s.add(b[:-5])
    return s


def bab_done_set():
    return {int(os.path.basename(os.path.dirname(f))) for f in glob.glob(alat.P('syarah', '[0-9][0-9][0-9]', 'bab.json'))}


def show_daftar():
    done = done_set()
    bdone = bab_done_set()
    KB = alat.kitab()
    BB = alat.bab()
    tot_u, tot_d = 0, 0
    for k in KB:
        bs = [BB[bn] for bn in k['babs']]
        nu = sum(len(b['u']) for b in bs)
        nd = sum(1 for b in bs for u in b['u'] if u['id'] in done)
        tot_u += nu; tot_d += nd
        print(f"\n=== K{k['kn']:02d} {k['id']} ({k['ar']}) — {nd}/{nu} ===")
        for b in bs:
            bnu = len(b['u'])
            bnd = sum(1 for u in b['u'] if u['id'] in done)
            rng = f"{b['u'][0]['id']}–{b['u'][-1]['id']}" if bnu > 1 else b['u'][0]['id']
            bj = '✓bab' if b['bn'] in bdone else '    '
            print(f"  B{b['bn']:03d} [{rng:11s}] {bnd:2d}/{bnu:<2d} {bj}  {b['ar']}")
    print(f"\nTOTAL selesai: {tot_d} / {tot_u} unit · bab.json: {len(bdone)} / {len(BB)}")


def show_bab(bn):
    BB = alat.bab()
    if bn < 0 or bn >= len(BB):
        sys.exit(f'Bab {bn} tidak ada (0..{len(BB)-1})')
    b = BB[bn]
    k = alat.kitab()[b['kn']]
    done = done_set()
    si = alat.subul_index()
    print(f"Bab {bn} · {b['ar']}  (K{k['kn']:02d}: {k['id']})")
    print(f"Jumlah unit: {len(b['u'])} · syarah/{bn:03d}/bab.json: {'ADA' if os.path.exists(alat.P('syarah', f'{bn:03d}', 'bab.json')) else 'belum'}")
    print('-' * 92)
    tc = {'A': 0, 'B': 0, 'C': 0}
    for u in b['u']:
        uid = u['id']
        t = alat.tier_of(uid) if u['t'] == 'h' else '-'
        if t in tc: tc[t] += 1
        st = '✓' if uid in done else '·'
        info = si.get(uid)
        sub_s = f"Subul {info['pg']} (L{info['a']}..{info['b']}, {info['chars']}ch)" if info else 'Subul: cari manual'
        cab = ' [cabang]' if u.get('cab') else ''
        deg = u.get('deg', '-')
        print(f" {st} {uid:5s} (cno:{u['cno']:7s}) [T:{t}] [{deg:2s}] L={u['len']:3d} hlm.{u['pg']:<3d} | {sub_s}{cab}")
        print(f"       {u['tar']}")
    if b['bn'] > 0:
        print(f"\nRingkasan tier Bab {bn}: A={tc['A']}, B={tc['B']}, C={tc['C']}")


def show_unit(uid, show_subul=False, show_html=False):
    U = alat.units()
    if uid not in U:
        sys.exit(f'Unit {uid} tidak ada.')
    b, u = U[uid]
    k = alat.kitab()[b['kn']]
    t = alat.tier_of(uid) if u['t'] == 'h' else 'M'
    print(f"=== {uid} (cet. al-Fahl: {u['cno']}, hlm. {u['pg']}) · Bab {b['bn']} ({b['ar']}) · {k['id']} ===")
    if u['t'] == 'h':
        print(f"Tier terkunci: {t} · Derajat awal: {u['deg']} ({alat.DERAJAT.get(u['deg'], u['deg'])}) · Cabang: {u.get('cab', False)} · L={u['len']}")
        print(f"Perawi (tebakan): {u.get('rw', '-')} · Mukharrij: {', '.join(u.get('src') or []) or '-'}")
    print('\n--- MATAN ---')
    print(u['mt'] if show_html else alat.plain(u['mt']))
    if u.get('fn'):
        print('\n--- CATATAN KAKI AL-FAHL (takhrij & tahqiq) ---')
        for fn in u['fn']:
            print(f"[{fn['n']}] {fn['h']}")
    si = alat.subul_index().get(uid)
    if si:
        print(f"\n--- PETA SUBULUS SALAM: hlm. {si['pg']}–{si['pg_end']} (baris {si['a']}..{si['b']}, {si['chars']} ch) ---")
    else:
        print('\n--- PETA SUBULUS SALAM: tidak terpeta otomatis (cek hadits induk atau pakai `python3 cari.py subul "..."`) ---')
    if show_subul:
        if not si:
            print('Gunakan `python3 cari.py subul "..."` untuk mencari manual.')
            return
        B = alat.banding('subul')
        a, b_end = si['a'], min(si['b'], si['a'] + 320)
        print(f"\n=== SUBUL AS-SALAM (baris {a}..{b_end}) ===")
        for i in range(a, min(b_end, len(B['L']))):
            line = re.sub(r'PageV\d+P\d+', lambda mm: f" ‹akhir hlm. {B['PG'][i]}›", alat.bersih(B['L'][i])).strip()
            if line:
                print(f"{i:6d}  {line}")
        if si['b'] > b_end:
            print(f"… (masih ada sampai baris {si['b']}; lanjutkan dengan `python3 cari.py subul --baris {b_end}..{si['b']}`)")


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit()
    if '--daftar' in a:
        show_daftar(); return
    target = a[0]
    if target.isdigit():
        show_bab(int(target))
    elif re.fullmatch(r'[hm]\d+', target):
        show_unit(target, '--subul' in a, '--html' in a)
    else:
        print(__doc__)


if __name__ == '__main__':
    main()
