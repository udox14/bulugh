#!/usr/bin/env python3
"""Urai sumber/bulugh-alfahl.txt -> data.json (dan cek keselarasan 1-ke-1 catatan kaki al-Fahl).
Jalankan: python3 sumber/parse.py
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)

KITAB_ID = {
    'مقدمة المؤلف': 'Muqaddimah Ibnu Hajar',
    'كتاب الطهارة': 'Kitab Thaharah (Bersuci)',
    'كتاب الصلاة': 'Kitab Shalat',
    'كتاب الجنائز': 'Kitab Jenazah',
    'كتاب الزكاة': 'Kitab Zakat',
    'كتاب الصيام': 'Kitab Puasa',
    'كتاب الحج': 'Kitab Haji',
    'كتاب البيوع': 'Kitab Jual Beli & Muamalah',
    'كتاب النكاح': 'Kitab Nikah',
    'كتاب الطلاق': 'Kitab Talak & Urusan Rumah Tangga',
    'كتاب الجنايات': 'Kitab Jinayat (Pidana Jiwa & Anggota Badan)',
    'كتاب الحدود': 'Kitab Hudud (Hukuman Syar\'i)',
    'كتاب الجهاد': 'Kitab Jihad',
    'كتاب الأطعمة': 'Kitab Makanan & Sembelihan',
    'كتاب الأيمان والنذور': 'Kitab Sumpah & Nazar',
    'كتاب القضاء': 'Kitab Peradilan & Kesaksian',
    'كتاب العتق': 'Kitab Pembebasan Budak',
    'كتاب الجامع': 'Kitab al-Jami\' (Adab, Akhlak, Dzikir & Doa)',
}

SRC_PATTERNS = [
    ('Muttafaqun \'alaih', r'متفق\s+عليه|(?:أخرجه|رواه|أخرج)\s+الشيخان'),
    ('as-Sab\'ah', r'(?:أخرجه|رواه)\s+السبعة|للسبعة'),
    ('as-Sittah', r'(?:أخرجه|رواه)\s+الستة|للستة'),
    ('al-Khamsah', r'(?:أخرجه|رواه)\s+الخمسة|للخمسة'),
    ('al-Arba\'ah', r'(?:أخرجه|رواه)\s+الأربعة|لأصحاب\s+السنن|أصحاب\s+السنن|للأربعة'),
    ('ats-Tsalatsah', r'(?:أخرجه|رواه)\s+الثلاثة|للثلاثة'),
    ('al-Bukhari', r'ا?لبخاري'),
    ('Muslim', r'لمسلم|\bمسلم\b'),
    ('Abu Dawud', r'أب[وي]\s+داود'),
    ('at-Tirmidzi', r'ا?لترمذي'),
    ('an-Nasa\'i', r'ا?لنسائي'),
    ('Ibnu Majah', r'ابن\s+ماج[هة]'),
    ('Ahmad', r'ل?أحمد'),
    ('Malik', r'\bل?مالك\b'),
    ('asy-Syafi\'i', r'ا?لشافعي'),
    ('ad-Daraquthni', r'ا?لدارقطني'),
    ('al-Baihaqi', r'ا?لبيهقي'),
    ('Ibnu Hibban', r'ابن\s+حبان'),
    ('Ibnu Khuzaimah', r'ابن\s+خزيمة'),
    ('al-Hakim', r'ا?لحاكم'),
    ('ath-Thabarani', r'ا?لطبراني'),
    ('Ibnu Abi Syaibah', r'ابن\s+أبي\s+شيبة'),
    ('al-Bazzar', r'ا?لبزار'),
    ('ad-Darimi', r'ا?لدارمي'),
    ('Ibnu al-Jarud', r'ابن\s+الجارود'),
]


def clean_ar(s):
    s = re.sub(r'\bms\d+\b', '', s)
    s = re.sub(r'\n~~\s*', ' ', s)
    s = re.sub(r'\n#\s*', '\n', s)
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r' ?\n ?', '\n', s)
    # Rapikan tanda baca Latin/aneh dari teks Syamilah OpenITI
    s = s.replace('?', '؟').replace(';', '؛').replace(',', '،')
    return s.strip()


def clean_heading(h):
    h = re.sub(r'^###\s*\|+\s*(?:AUTO\s+|CHECK\s+)?', '', h)
    h = re.sub(r'\bms\d+\b', '', h)
    h = h.strip().strip('[]').strip()
    return re.sub(r'\s+', ' ', h)


def extract_src(text):
    plain = re.sub(r'<[^>]+>', '', text)
    found = []
    for label, rx in SRC_PATTERNS:
        if re.search(rx, plain):
            found.append(label)
    return found[:4]


def detect_deg(fns, matan_plain):
    """Tebak derajat awal hadits dari catatan kaki al-Fahl (dan komentar Ibnu Hajar).
    Kode: sh=Shahih, hs=Hasan, df=Dha'if, mq=Mauquf, kh=Diperselisihkan, tq=Lihat takhrij."""
    if not fns:
        if 'متفق عليه' in matan_plain or 'أخرجه البخاري' in matan_plain or 'رواه البخاري' in matan_plain or 'أخرجه مسلم' in matan_plain or 'رواه مسلم' in matan_plain:
            return 'sh'
        return 'tq'
    first_lines = [fn['h'].strip().split('\n')[0][:180] for fn in fns]
    joined = ' | '.join(first_lines)
    for line in reversed(first_lines):
        if re.match(r'^(?:حديث\s+)?صحيح\b|^(?:إسناده|سنده)\s+صحيح\b', line):
            return 'sh'
        if re.match(r'^(?:حديث\s+)?حسن\s+لغيره|^(?:حديث\s+)?حسن\b|^(?:إسناده|سنده)\s+حسن\b', line):
            return 'hs'
        if re.match(r'^موقوف\s+صحيح|^صحيح\s+موقوف|^موقوف\b', line):
            return 'mq'
        if re.match(r'^(?:حديث\s+)?ضعيف|^(?:إسناده|سنده)\s+ضعيف|^منكر|^مرسل|^معلول|^موضوع|^باطل|^لا يصح', line):
            return 'df'
    if re.search(r'ضعيف|منكر|لا يصح|معلول|مرسل', joined):
        if re.search(r'صحيح|حسن', joined):
            return 'kh'
        return 'df'
    if re.search(r'موقوف', joined):
        return 'mq'
    if re.search(r'صحيح|البخاري.*ومسلم|متفق عليه', joined):
        return 'sh'
    if re.search(r'حسن', joined):
        return 'hs'
    return 'tq'


def detect_rawi(matan_plain, prev_rawi):
    """Ekstrak nama sahabat perawi dan tandai apakah hadits ini cabang/penguat."""
    s = matan_plain.strip()
    is_cabang = bool(re.match(
        r'^(?:و?ل(?:لبخاري|مسلم|أبي داود|لترمذي|لنسائي|ابن ماجه|أحمد|لبيهقي|لدارقطني|لحاكم|ابن خزيمة|ابن حبان|أصحاب السنن|لأربعة|لثلاثة|لخمسة|لستة|لسبعة|ه\b|هما\b|الطبراني|لشافعي|مالك)|'
        r'وفي\s+(?:رواية|لفظ)|زاد\s+|وزاد\s+)', s
    ))
    # Cek apakah cabang menyebut sahabat lain (mis. 'وللترمذي من حديث أبي هريرة' atau 'وله عن طلق')
    head = s[:120]
    m_alt = re.search(
        r'(?:من\s+حديث|أخرج\s+\S+\s+عن|وله\s+عن|ول\S+\s+عن)\s+(.+?)(?:\s*[-–]\s*رضي|\s+رضي\s+الله|\s+قال[ت]?[:؛،\s]|\s+أن\s+|\s+نحوه|\s*[:؛،«])',
        head
    )
    if m_alt:
        rw = re.sub(r'\s+', ' ', m_alt.group(1)).strip(' -–،؛:')
        if 2 <= len(rw) <= 55:
            return rw, is_cabang
    if is_cabang:
        return prev_rawi, True
    if re.match(r'^و?عنهما\b|^و?عنها\b|^و?عنه\b', s):
        return prev_rawi, False
    m = re.match(
        r'^و?عن\s+(.+?)(?:\s*[-–]\s*رضي|\s+رضي\s+الله|\s+قال[ت]?[:؛،\s]|\s+أن\s+|\s+عن\s+النبي|\s+أنه|\s+أنها|\s+في\s+قصة|\s*[:؛،])',
        s
    )
    if m:
        rw = re.sub(r'\s+', ' ', m.group(1)).strip(' -–،؛:')
        if 2 <= len(rw) <= 55:
            return rw, False
    return prev_rawi, False


def format_matan_html(raw_text):
    """Format teks hadits jadi HTML bersih dengan <span class="hd"> dan <sup class="fn">."""
    # Ganti placeholder @@FN:n@@ nanti setelah split paragraf
    t = clean_ar(raw_text)
    # Bungkus sabda Nabi dalam tanda «…» dengan <span class="hd">
    t = re.sub(r'«([^»]+)»', r'<span class="hd">«\1»</span>', t)
    paras = [p.strip() for p in t.split('\n') if p.strip()]
    html = ''.join(f'<p>{p}</p>' for p in paras)
    return html


def make_tar(plain_text):
    """Cuplikan pendek Arab untuk daftar isi/pencarian."""
    # Utamakan isi dalam «…» bila ada
    m = re.search(r'«([^»]{6,120})»', plain_text)
    s = m.group(1) if m else plain_text
    s = re.sub(r'\[\d+\]', '', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return (s[:72] + '…') if len(s) > 72 else s


def main():
    raw = open(P('sumber', 'bulugh-alfahl.txt'), encoding='utf-8').read()
    m_fn = re.search(r'\nPageV01P\d+:\n', raw)
    if not m_fn:
        sys.exit('GALAT: blok catatan kaki tidak ditemukan di bulugh-alfahl.txt')

    body_raw = raw[:m_fn.start()]
    fn_raw = raw[m_fn.start():]

    # 1. Urai semua 2.117 catatan kaki secara berurutan
    fn_entries = []
    for block in re.split(r'\n(?=PageV01P\d+:)', fn_raw.strip()):
        pm = re.match(r'PageV01P(\d+):\s*\n?(.*)', block, re.S)
        if not pm:
            continue
        pg = int(pm.group(1))
        content = pm.group(2).strip()
        for part in re.split(r'(?m)^(?=\(¬\d+\))', content):
            part = part.strip()
            if not part:
                continue
            nm = re.match(r'\(¬(\d+)\)\s*(.*)', part, re.S)
            if nm:
                fn_entries.append({
                    'pg': pg,
                    'n': int(nm.group(1)),
                    'h': clean_ar(nm.group(2)),
                })

    # 2. Ganti setiap (¬N) di body_raw dengan token unik @@FNIDX:idx@@ sambil verifikasi 1-ke-1
    fn_cursor = [0]
    def repl_fn(mm):
        idx = fn_cursor[0]
        n = int(mm.group(1))
        if idx >= len(fn_entries) or fn_entries[idx]['n'] != n:
            sys.exit(f'GALAT keselarasan catatan kaki pada indeks {idx}: body={n}')
        fn_cursor[0] += 1
        return f'@@FNIDX:{idx}@@'

    body_tagged = re.sub(r'\(¬(\d+)\)', repl_fn, body_raw)
    assert fn_cursor[0] == len(fn_entries), f'Tidak cocok: {fn_cursor[0]} vs {len(fn_entries)}'

    # 3. Bersihkan milestone msNNN, potong mulai Muqaddimah Ibnu Hajar
    body_tagged = re.sub(r'\bms\d+\b\s*', '', body_tagged)
    muq_pos = body_tagged.find('### | CHECK [مقدمة المؤلف]')
    if muq_pos < 0:
        sys.exit('GALAT: Muqaddimah Ibnu Hajar tidak ditemukan')
    main_body = body_tagged[muq_pos:]

    # 4. Tandai nomor halaman per posisi karakter (PageV01Pxxx berada di AKHIR halaman tsb)
    # Kita sisipkan marker halaman yang mudah dilacak sambil menghapus PageV01Pxxx dari teks
    # Pendekatan bersih: setiap token PageV01Pxxx menutup teks sebelumnya -> kita bangun peta halaman per offset
    pg_marks = [(mm.start(), int(mm.group(1))) for mm in re.finditer(r'PageV01P(\d+)', main_body)]
    def page_at(pos):
        for off, pg in pg_marks:
            if off >= pos:
                return pg
        return pg_marks[-1][1] + 1 if pg_marks else 1

    # 5. Terapkan koreksi sumber jika ada
    kor_path = P('sumber', 'koreksi.json')
    koreksi = json.load(open(kor_path, encoding='utf-8')).get('ganti', []) if os.path.exists(kor_path) else []

    # 6. Pisahkan menjadi 18 Kitab (kn=0..17), Bab (bn=0..107), dan Hadits (no=1..1568)
    kitab_chunks = [(mm.start(), mm.group(0)) for mm in re.finditer(r'^### \| .*$', main_body, re.M)]
    KITAB = []
    BAB = []
    h_seq = 0
    prev_rawi = ''

    # Siapkan fungsi renumber footnote per hadits (1..k)
    def extract_and_render_fns(text_chunk):
        idxs = [int(x) for x in re.findall(r'@@FNIDX:(\d+)@@', text_chunk)]
        fns = []
        mapping = {}
        for local_n, gidx in enumerate(idxs, 1):
            mapping[gidx] = local_n
            fns.append({'n': local_n, 'h': fn_entries[gidx]['h']})
        rendered = re.sub(r'@@FNIDX:(\d+)@@', lambda mm: f'<sup class="fn">{mapping[int(mm.group(1))]}</sup>', text_chunk)
        return rendered, fns

    for ki, (k_start, k_line) in enumerate(kitab_chunks):
        k_end = kitab_chunks[ki + 1][0] if ki + 1 < len(kitab_chunks) else len(main_body)
        k_ar = clean_heading(k_line)
        k_id = KITAB_ID.get(k_ar, k_ar)
        k_chunk = main_body[k_start + len(k_line):k_end]
        k_offset = k_start + len(k_line)
        k_babs = []

        if ki == 0:
            # Muqaddimah Ibnu Hajar (kn=0, bn=0)
            muq_clean = re.sub(r'PageV01P\d+', '', k_chunk)
            rendered, fns = extract_and_render_fns(muq_clean)
            mt_html = format_matan_html(rendered)
            plain_t = re.sub(r'<[^>]+>', '', mt_html)
            bn = len(BAB)
            k_babs.append(bn)
            BAB.append({
                'bn': bn,
                'kn': ki,
                'ar': 'مقدمة المؤلف',
                'id': 'Muqaddimah Ibnu Hajar',
                'u': [{
                    'id': 'm0',
                    't': 'm',
                    'no': 0,
                    'cno': '0',
                    'pg': page_at(k_offset),
                    'tar': 'مقدمة بلوغ المرام واصطلاحات المؤلف',
                    'mt': mt_html,
                    'fn': fns,
                    'len': len(plain_t),
                }]
            })
            KITAB.append({'kn': ki, 'ar': k_ar, 'id': k_id, 'babs': k_babs})
            continue

        # Temukan semua sub-bab (### || ...) dalam kitab ini
        bab_matches = list(re.finditer(r'^### \|\| .*$', k_chunk, re.M))
        segments = []
        # Cek apakah ada hadits sebelum bab pertama (atau kitab tanpa sub-bab sama sekali)
        first_bab_start = bab_matches[0].start() if bab_matches else len(k_chunk)
        pre_text = k_chunk[:first_bab_start]
        if re.search(r'#\s*\d{1,4}(?:\s*و\s*\d{1,4})?\s*-\s*', pre_text):
            # Nama bab pembuka kitab
            pre_ar = k_ar if not bab_matches else f'{k_ar} (أحاديث افتتاح الكتاب)'
            segments.append((pre_ar, k_offset, pre_text, True))
        for bi, bm in enumerate(bab_matches):
            b_start = bm.end()
            b_end = bab_matches[bi + 1].start() if bi + 1 < len(bab_matches) else len(k_chunk)
            b_ar = clean_heading(bm.group(0))
            segments.append((b_ar, k_offset + b_start, k_chunk[b_start:b_end], False))

        for seg_ar, seg_off, seg_text, is_intro_bab in segments:
            # Cari setiap hadits `# N -` atau `# N و M -`
            h_matches = list(re.finditer(r'#\s*(\d{1,4})(?:\s*و\s*(\d{1,4}))?\s*-\s*', seg_text))
            if not h_matches:
                continue
            bn = len(BAB)
            k_babs.append(bn)
            units = []
            for hi, hm in enumerate(h_matches):
                h_seq += 1
                h_start = hm.end()
                h_end = h_matches[hi + 1].start() if hi + 1 < len(h_matches) else len(seg_text)
                n1 = hm.group(1)
                n2 = hm.group(2)
                cno = f'{n1}–{n2}' if n2 else n1
                h_raw = seg_text[h_start:h_end]
                # Buang sisa penutup kitab (jika ada setelah hadits terakhir)
                h_raw = re.sub(r'PageV01P\d+', '', h_raw)
                # Terapkan koreksi khusus jika cocok nomor urut
                for k_item in koreksi:
                    if k_item.get('no') == h_seq and k_item['cari'] in h_raw:
                        h_raw = h_raw.replace(k_item['cari'], k_item['ganti'], 1)
                rendered, fns = extract_and_render_fns(h_raw)
                mt_html = format_matan_html(rendered)
                plain_t = re.sub(r'<sup[^>]*>.*?</sup>', '', mt_html)
                plain_t = re.sub(r'<[^>]+>', '', plain_t).strip()
                rw, is_cabang = detect_rawi(plain_t, prev_rawi)
                prev_rawi = rw
                src = extract_src(mt_html)
                deg = detect_deg(fns, plain_t)
                units.append({
                    'id': f'h{h_seq}',
                    't': 'h',
                    'no': h_seq,
                    'cno': cno,
                    'pg': page_at(seg_off + hm.start()),
                    'rw': rw,
                    'cab': is_cabang,
                    'src': src,
                    'deg': deg,
                    'tar': make_tar(plain_t),
                    'mt': mt_html,
                    'fn': fns,
                    'len': len(plain_t),
                })
            BAB.append({
                'bn': bn,
                'kn': ki,
                'ar': seg_ar,
                'id': '',
                'pembuka': is_intro_bab,
                'u': units,
            })
        KITAB.append({'kn': ki, 'ar': k_ar, 'id': k_id, 'babs': k_babs})

    # Verifikasi tidak ada sisa @@FNIDX@@ di data
    out_obj = {'KITAB': KITAB, 'BAB': BAB}
    out_str = json.dumps(out_obj, ensure_ascii=False, indent=1)
    assert '@@FNIDX:' not in out_str, 'GALAT: masih ada token @@FNIDX@@ tersisa!'

    with open(P('data.json'), 'w', encoding='utf-8') as f:
        f.write(out_str)

    # Tulis jilid.json (4 jilid seimbang & utuh per Kitab)
    # Cari batas bn per kitab
    def bn_range(k_from, k_to):
        bs = [b for k in KITAB if k_from <= k['kn'] <= k_to for b in k['babs']]
        return min(bs), max(bs)

    j_specs = [
        ('Jilid 1 · Ibadah I: Thaharah & Shalat', 'Bulughul-Maram-1.html', 0, 2),
        ('Jilid 2 · Ibadah II: Jenazah, Zakat, Puasa & Haji', 'Bulughul-Maram-2.html', 3, 6),
        ('Jilid 3 · Muamalah, Nikah & Talak', 'Bulughul-Maram-3.html', 7, 9),
        ('Jilid 4 · Jinayat, Hudud, Jihad, Qadha & al-Jami\'', 'Bulughul-Maram-4.html', 10, 17),
    ]
    JILID = []
    for nama, fname, kf, kt in j_specs:
        d, s = bn_range(kf, kt)
        nh = sum(len(BAB[b]['u']) for b in range(d, s + 1) if b > 0)
        JILID.append({'nama': nama, 'file': fname, 'kitab_dari': kf, 'kitab_sampai': kt, 'dari': d, 'sampai': s, 'hadits': nh})
    with open(P('jilid.json'), 'w', encoding='utf-8') as f:
        json.dump(JILID, f, ensure_ascii=False, indent=2)

    # Laporan ringkas
    tot_h = sum(len(b['u']) for b in BAB if b['bn'] > 0)
    tot_fn = sum(len(u['fn']) for b in BAB for u in b['u'])
    deg_cnt = {}
    cab_cnt = 0
    for b in BAB:
        for u in b['u']:
            if u['t'] == 'h':
                deg_cnt[u['deg']] = deg_cnt.get(u['deg'], 0) + 1
                if u['cab']:
                    cab_cnt += 1
    lines = [
        f'Parse selesai: {len(KITAB)} kitab (termasuk Muqaddimah), {len(BAB)} bab (0..{len(BAB)-1}), {tot_h} hadits, {tot_fn} catatan kaki al-Fahl.',
        f'Hadits cabang/penguat terdeteksi: {cab_cnt} ({cab_cnt*100/tot_h:.1f}%).',
        f'Sebaran derajat awal (al-Fahl): {json.dumps(deg_cnt, ensure_ascii=False)}',
        '',
        '=== Pembagian 4 Jilid ===',
    ]
    for j in JILID:
        lines.append(f"  {j['file']}: {j['nama']} (Bab {j['dari']}–{j['sampai']}, {j['hadits']} hadits)")
    lines.append('\n=== Daftar Kitab & Bab ===')
    for k in KITAB:
        nh = sum(len(BAB[b]['u']) for b in k['babs'])
        lines.append(f"K{k['kn']:02d} {k['ar']} — {k['id']} ({len(k['babs'])} bab, {nh} unit)")
        for bn in k['babs']:
            b = BAB[bn]
            if b['u'] and b['u'][0]['t'] == 'h':
                r = f"h{b['u'][0]['no']}–h{b['u'][-1]['no']}"
            else:
                r = 'm0'
            lines.append(f"   B{bn:03d} [{r:11s}] ({len(b['u']):2d}) {b['ar']}")
    report = '\n'.join(lines)
    with open(P('sumber', 'laporan-parse.txt'), 'w', encoding='utf-8') as f:
        f.write(report)
    print('\n'.join(lines[:14]))


if __name__ == '__main__':
    main()
