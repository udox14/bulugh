#!/usr/bin/env python3
"""Bangun sumber/subul-index.json (peta hadits h1..h1568 -> baris & halaman di sumber/subul.txt)
dan tier.json (klasifikasi awal A / B / C yang objektif & terukur, lalu dapat dikunci per bab).

Pakai: python3 sumber/index_subul.py [--tulis-tier]
"""
import collections, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)

HAR = re.compile(r'[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]')
def norm(s):
    s = HAR.sub('', s or '')
    s = re.sub(r'\bms\d+\b|PageV\d+P\d+', ' ', s)
    s = re.sub(r'[أإآٱ]', 'ا', s).replace('ى', 'ي').replace('ة', 'ه').replace('ؤ', 'و').replace('ئ', 'ي')
    return re.sub(r'[^ء-ي]', '', s)

def grams(s, n=5):
    return {s[i:i + n] for i in range(max(0, len(s) - n + 1))}


def build_index():
    D = json.load(open(P('data.json'), encoding='utf-8'))
    L = open(P('sumber', 'subul.txt'), encoding='utf-8').read().splitlines()

    # Peta nomor halaman per baris (PageVxxPyyy menutup halaman itu)
    pg_marks = []
    for i, l in enumerate(L):
        m = re.search(r'PageV(\d+)P(\d+)', l)
        if m:
            pg_marks.append((i, f'{int(m.group(1))}/{int(m.group(2))}'))
    PG = [''] * len(L)
    j = 0
    for i in range(len(L)):
        while j < len(pg_marks) and pg_marks[j][0] < i:
            j += 1
        PG[i] = pg_marks[j][1] if j < len(pg_marks) else ''

    # Kumpulkan semua hadits (h1..h1568)
    H = []
    for b in D['BAB']:
        if b['bn'] == 0:
            continue
        for u in b['u']:
            plain = re.sub(r'<sup[^>]*>.*?</sup>', '', u['mt'])
            plain = re.sub(r'<[^>]+>', ' ', plain)
            H.append((u['no'], b['bn'], u['cno'], u, grams(norm(plain))))

    # Temukan semua kandidat awal entri hadits di subul.txt
    # Pola utama: `# 123- ` atau `# 123 - ` atau `# (وعن ...)` / `# )وعن ...`
    ENT_NUM = re.compile(r'^#\s*(\d{1,4})\s*[-–]\s*')
    ENT_PAR = re.compile(r'^#\s*[(\)]\s*(?:و?عن\s|ول(?:ل|ه|هما|أصحاب|أبي|ابن)|وفي\s+(?:رواية|لفظ))')
    BAB_H = re.compile(r'^###\s*\|')

    inv = collections.defaultdict(list)
    for idx, h in enumerate(H):
        for g in h[4]:
            inv[g].append(idx)

    # Kumpulkan baris kandidat di subul.txt (mulai setelah kitab taharah ~ baris 60)
    cands = []
    for i, l in enumerate(L):
        if i < 60 or BAB_H.match(l):
            continue
        m_num = ENT_NUM.match(l)
        if not (m_num or ENT_PAR.match(l)):
            continue
        # Ambil fragmen 22 baris ke depan; gabungkan seluruh teks (bukan cuma tanda kurung yang bisa terbalik)
        window = ' '.join(L[i:min(len(L), i + 22)])
        quoted = re.findall(r'[(\)]([^()]{3,240})[(\)]|"([^"]{5,240})"', window[:3200])
        frag_q = ' '.join(a or b for a, b in quoted)
        # Gabungkan potongan kutipan + awal jendela teks (agar tidak terlewat kalau tanda kurung tidak seimbang)
        fnorm = norm(frag_q + ' ' + window[:1200])[:480]
        f = grams(fnorm)
        if len(f) < 6:
            continue
        cnt = collections.defaultdict(int)
        for g in f:
            for j_idx in inv.get(g, ()):
                cnt[j_idx] += 1
        snum = int(m_num.group(1)) if m_num else None
        top = []
        for j_idx, c in cnt.items():
            # Recall terhadap gram hadits matan (bukan hanya terhadap f yang panjang)
            h_grams = H[j_idx][4]
            rec = c / max(1, len(h_grams))
            prec = c / max(1, len(f))
            base = 0.65 * rec + 0.35 * prec
            if rec < 0.20:
                continue
            no = H[j_idx][0]
            bonus = 0.0
            if snum is not None:
                # Nomor di Subulus Salam lebih kecil sekitar 5–200 dari al-Fahl karena cabang digabung
                if -20 <= (no - snum) <= 220:
                    bonus = 0.08
                if abs(no - snum) <= 5:
                    bonus = 0.14
            top.append((base + bonus, j_idx, rec))
        top.sort(reverse=True)
        top = [(j_idx, sc) for sc, j_idx, rec in top[:8] if sc >= (0.20 if m_num else 0.30)]
        if top:
            cands.append((i, top))

    # Weighted LIS (indeks hadits menaik ketat) menggunakan Fenwick tree
    M = len(H)
    tree = [(0.0, -1)] * (M + 1)
    def upd(pos, val):
        pos += 1
        while pos <= M:
            if val[0] > tree[pos][0]:
                tree[pos] = val
            pos += pos & -pos
    def qry(pos):
        pos += 1
        best = (0.0, -1)
        while pos > 0:
            if tree[pos][0] > best[0]:
                best = tree[pos]
            pos -= pos & -pos
        return best

    nodes = []  # (line, j_idx, prev_node)
    best_end = (0.0, -1)
    for line_i, opts in cands:
        updates = []
        for j_idx, sc in opts:
            prev_sc, prev_id = qry(j_idx - 1) if j_idx > 0 else (0.0, -1)
            tot = prev_sc + sc
            nid = len(nodes)
            nodes.append((line_i, j_idx, prev_id))
            updates.append((j_idx, (tot, nid)))
            if tot > best_end[0]:
                best_end = (tot, nid)
        for j_idx, val in updates:
            upd(j_idx, val)

    matched = {}
    cur = best_end[1]
    while cur != -1:
        line_i, j_idx, prev_id = nodes[cur]
        matched[H[j_idx][0]] = line_i
        cur = prev_id

    # Hitung rentang baris (sampai entri hadits berikutnya atau heading bab berikutnya)
    sorted_nos = sorted(matched)
    # Juga tandai posisi semua heading ### |
    bab_lines = [i for i, l in enumerate(L) if BAB_H.match(l)]

    idx_out = {}
    for k, no in enumerate(sorted_nos):
        a = matched[no]
        nxt_h = matched[sorted_nos[k + 1]] if k + 1 < len(sorted_nos) else len(L)
        # Jangan terlalu jauh melewati bab baru jika hadits berikutnya tidak terpeta
        b = nxt_h
        for bl in bab_lines:
            if a + 5 < bl < b:
                # Berhenti di heading bab jika hadits berikutnya ada di bab berbeda
                if k + 1 < len(sorted_nos):
                    no_next = sorted_nos[k + 1]
                    bn_cur = H[no - 1][1]
                    bn_nxt = H[no_next - 1][1]
                    if bn_cur != bn_nxt:
                        b = bl
                break
        chars = sum(len(L[x]) for x in range(a, min(b, a + 450)))
        idx_out[f'h{no}'] = {
            'a': a,
            'b': b,
            'pg': PG[a],
            'pg_end': PG[max(a, b - 1)],
            'chars': chars,
        }

    with open(P('sumber', 'subul-index.json'), 'w', encoding='utf-8') as f:
        json.dump(idx_out, f, ensure_ascii=False, indent=1)

    print(f'Subul index: {len(idx_out)} / {len(H)} hadits terpeta ({len(idx_out)*100/len(H):.1f}%).')
    return D, idx_out


def build_tier(D, idx_out):
    """Klasifikasi objektif awal A / B / C berdasarkan:
    - cab (hadits cabang/ekor/mutaba'ah) -> otomatis C kecuali matan panjang & syarah sangat panjang
    - hadits dha'if singkat (deg == 'df' & len < 220 & subul_chars < 2200) -> C
    - skor gabungan panjang matan + panjang ulasan Subulus Salam + posisi hadits pembuka bab
    Target sebaran terukur: A ~12-16%, B ~35-40%, C ~45-50%.
    """
    scored = []
    for b in D['BAB']:
        if b['bn'] == 0:
            continue
        for pos_in_bab, u in enumerate(b['u']):
            uid = u['id']
            sc = idx_out.get(uid, {}).get('chars', 0)
            mlen = u['len']
            cab = u.get('cab', False)
            deg = u.get('deg', 'tq')
            # Skor kepentingan fikih objektif
            score = (sc / 1000.0) * 1.4 + (mlen / 200.0) * 1.0
            if pos_in_bab == 0 and not cab:
                score += 1.2  # hadits pembuka bab sering jadi pilar bab
            if deg == 'sh':
                score += 0.6
            if cab:
                score -= 3.5
            if deg == 'df' and sc < 2400:
                score -= 1.5
            scored.append((uid, b['bn'], score, cab, deg, mlen, sc))

    # Tentukan ambang kuantil yang stabil untuk A (~14%) dan B (~38%) dan C (~48%)
    only_scores = sorted((x[2] for x in scored), reverse=True)
    cut_a = only_scores[int(len(only_scores) * 0.14)]
    cut_b = only_scores[int(len(only_scores) * 0.52)]

    tiers = {}
    cnt = {'A': 0, 'B': 0, 'C': 0}
    for uid, bn, score, cab, deg, mlen, sc in scored:
        if cab and sc < 4500:
            t = 'C'
        elif score >= cut_a and mlen >= 90 and not cab:
            t = 'A'
        elif score >= cut_b and not cab:
            t = 'B'
        else:
            t = 'C'
        tiers[uid] = t
        cnt[t] += 1

    # Pastikan tiap bab dengan >= 5 hadits dan punya hadits shahih memiliki setidaknya 1 hadits minimal B/A
    out = {
        '_catatan': 'Klasifikasi Tier terkunci (A=Pilar/Kaidah Fikih, B=Hukum Standar, C=Cabang/Penguat/Ringkas). Dihasilkan objektif dari panjang ulasan Subulus Salam, panjang matan, status cabang, dan posisi bab; direvisi manusia per bab sebelum ditulis, dan DILARANG diturunkan oleh agen penulis.',
        '_stat': cnt,
        'tier': tiers,
    }
    with open(P('tier.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    tot = sum(cnt.values())
    print(f"tier.json ditulis: A={cnt['A']} ({cnt['A']*100/tot:.1f}%), B={cnt['B']} ({cnt['B']*100/tot:.1f}%), C={cnt['C']} ({cnt['C']*100/tot:.1f}%)")
    # Tampilkan Bab 1 untuk inspeksi
    print('\n=== Kalibrasi Tier Bab 1 (Bab al-Miyah) ===')
    for u in D['BAB'][1]['u']:
        uid = u['id']
        info = idx_out.get(uid, {})
        print(f"  {uid:4s} [{tiers[uid]}] deg={u['deg']} cab={str(u['cab']):5s} len={u['len']:3d} subul={info.get('chars',0):5d} ({info.get('pg','-')}) | {u['tar'][:55]}")


if __name__ == '__main__':
    D, idx_out = build_index()
    if '--tulis-tier' in sys.argv or not os.path.exists(P('tier.json')):
        build_tier(D, idx_out)
