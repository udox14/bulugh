#!/usr/bin/env python3
"""Gerbang mutu Bulughul Maram (target: TOTAL ISSUES: 0).

  python3 cek_mutu.py h1              -> cek satu hadits
  python3 cek_mutu.py h1..h5          -> cek rentang hadits
  python3 cek_mutu.py 1               -> cek syarah/001/bab.json
  python3 cek_mutu.py 1 --lengkap     -> cek bab.json + seluruh hadits Bab 1 + anti-boilerplate & variasi SVG
  python3 cek_mutu.py buku            -> cek syarah/buku.json
  python3 cek_mutu.py m0              -> cek Muqaddimah Ibnu Hajar
"""
import glob, html.parser, json, os, re, sys
import alat

# ------------------------------------------------------------------ konfigurasi ambang (hanya diubah atas izin Udox)
AMBANG = {
    'A': dict(st=220, mf=4, mf_max=14, sb=200, ex=2400, h4=4, hk=800, hk_tbl=True, dalil=2, is_=450, nt=True),
    'B': dict(st=160, mf=3, mf_max=12, sb=140, ex=1200, h4=2, hk=350, hk_tbl=False, dalil=1, is_=280, nt=False),
    'C': dict(st=100, mf=1, mf_max=10, sb=0,   ex=450,  h4=1, hk=140, hk_tbl=False, dalil=0, is_=140, nt=False),
}

KATALOG_SVG = {
    'pohon', 'sungai', 'timeline', 'peta', 'spektrum', 'timbangan', 'perisai',
    'cermin', 'kosmos', 'lingkaran', 'radial', 'venn', 'tangga', 'piramida',
    'gunung', 'jembatan', 'siklus', 'gelombang', 'naskah', 'simpul', 'matriks',
    'kartu', 'alur',
}

SV_CLASSES = {
    'sv-box', 'sv-acc', 'sv-q', 'sv-gold', 'sv-bad',
    'sv-t', 'sv-s', 'sv-n', 'sv-ar', 'sv-cn',
    'sv-acc-t', 'sv-q-t', 'sv-gold-t', 'sv-bad-t', 'sv-ln',
}

JARGON_BARAT = re.compile(
    r'\b(epistemolog\w*|ontolog\w*|eksistensial\w*|pedagogi\w*|retorik\w*|retoris|'
    r'dialektis|hermeneutik\w*|diskursus|paradigma|konstruksi sosial|heresiografi|'
    r'doksografi|fenomenolog\w*|hegemoni|normativitas|historisitas)\b', re.I
)

INTERNAL_WORD = re.compile(r'\b(unit\s+ini|halaman\s+ini|kode\s+h\d+)\b', re.I)

CITE_MAP = {
    'Subul as-Salam': 'subul',
    'al-Badr at-Tamam': 'badr',
    'at-Talkhish al-Habir': 'talkhis',
}

VOID_TAGS = {'br', 'hr', 'img', 'input', 'meta', 'link', 'path', 'circle', 'ellipse', 'rect', 'line', 'polygon', 'polyline', 'col', 'source'}

UNIT_FIELDS = {'id', 'title', 'tier', 'deg', 'mt', 'tr', 'st', 'mf', 'mfn', 'sb', 'ex', 'hk', 'is', 'nt', 'catatan'}
BAB_FIELDS = {'bn', 'id', 'intro', 'pohon', 'ks', 'catatan'}
BUKU_FIELDS = {'pengantar', 'biografi', 'istilah', 'peta', 'catatan'}


class TagChecker(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []
        self.errs = []
    def handle_starttag(self, tag, attrs):
        if tag not in VOID_TAGS:
            self.stack.append(tag)
    def handle_startendtag(self, tag, attrs):
        pass
    def handle_endtag(self, tag):
        if tag in VOID_TAGS:
            return
        if not self.stack:
            self.errs.append(f'tag tutup berlebih </{tag}>')
        elif self.stack[-1] == tag:
            self.stack.pop()
        else:
            self.errs.append(f'tag tidak seimbang: harap </{self.stack[-1]}>, dapat </{tag}>')
            if tag in self.stack:
                while self.stack and self.stack[-1] != tag:
                    self.stack.pop()
                if self.stack:
                    self.stack.pop()
    def done(self):
        for t in reversed(self.stack):
            self.errs.append(f'tag <{t}> tidak ditutup')
        return self.errs


def tag_balance(h):
    p = TagChecker()
    try:
        p.feed(h or '')
    except Exception as e:
        return [f'HTML rusak: {e}']
    return p.done()


def check_svgs(html_str, issues, prefix):
    """SVG OPSIONAL; tapi bila dipakai, wajib memenuhi standar kualitas."""
    bentuks = []
    for m in re.finditer(r'<svg\b([^>]*)>(.*?)</svg>', html_str or '', re.S | re.I):
        attrs, body = m.group(1), m.group(2)
        mb = re.search(r'data-bentuk="([^"]+)"', attrs)
        if not mb:
            issues.append(f'{prefix} [SVG] wajib atribut data-bentuk="..." dari KATALOG')
            bentuk = ''
        else:
            bentuk = mb.group(1)
            if bentuk not in KATALOG_SVG:
                issues.append(f'{prefix} [SVG] data-bentuk="{bentuk}" tidak ada di KATALOG')
        bentuks.append(bentuk)
        if re.search(r'#[0-9a-fA-F]{3,6}\b', attrs + body):
            issues.append(f'{prefix} [SVG] dilarang warna #hex hardcode (pakai kelas sv-* atau var(--...))')
        for cm in re.finditer(r'class="([^"]+)"', body):
            for c in cm.group(1).split():
                if c not in SV_CLASSES:
                    issues.append(f'{prefix} [SVG] kelas tidak resmi "{c}"')
        rects = len(re.findall(r'<rect\b', body))
        curves = len(re.findall(r'<(?:circle|ellipse|path|polygon)\b', body))
        if curves == 0:
            issues.append(f'{prefix} [SVG] harus memuat minimal 1 circle/ellipse/path/polygon')
        if bentuk not in ('matriks', 'kartu') and rects >= 4 and rects / max(1, rects + curves) >= 0.75:
            issues.append(f'{prefix} [SVG] terlalu monoton (kotak rect >= 75%)')
    return bentuks


def check_dalil(html_str, issues, prefix):
    """Validasi setiap <figure class="dalil"> terhadap sumber/subul|badr|talkhis."""
    cnt = 0
    for m in re.finditer(r'<figure\s+class="dalil"[^>]*>(.*?)</figure>', html_str or '', re.S):
        cnt += 1
        blk = m.group(1)
        mq = re.search(r'<p\s+class="dq"[^>]*>(.*?)</p>', blk, re.S)
        mc = re.search(r'<cite>(.*?)</cite>', blk, re.S)
        if not mq or not mc:
            issues.append(f'{prefix} [DALIL] figure.dalil wajib punya <p class="dq"> dan <cite>')
            continue
        qtext = re.sub(r'<[^>]+>', '', mq.group(1)).strip()
        cite = re.sub(r'<[^>]+>', '', mc.group(1)).strip()
        cm = re.match(r'^(Subul as-Salam|al-Badr at-Tamam|at-Talkhish al-Habir),\s*(\d+)/(\d+)(?:[–-](\d+))?$', cite)
        if not cm:
            issues.append(f'{prefix} [DALIL] format <cite> salah: "{cite}" (harus "Subul as-Salam, j/h" dll.)')
            continue
        key = CITE_MAP[cm.group(1)]
        cv, cp1 = int(cm.group(2)), int(cm.group(3))
        cp2 = int(cm.group(4)) if cm.group(4) else cp1
        ratio, pages = alat.cocok_kutipan(key, qtext)
        if ratio < 0.90:
            issues.append(f'{prefix} [DALIL] kutipan {cm.group(1)} rasio {ratio:.2f} < 0.90 (ambil persis via cari.py)')
        elif pages:
            ok_pg = any(int(p.split('/')[0]) == cv and (cp1 - 1 <= int(p.split('/')[1]) <= cp2 + 1) for p in pages)
            if not ok_pg:
                issues.append(f'{prefix} [DALIL] halaman <cite> {cv}/{cp1} tidak cocok dengan sumber ({", ".join(pages)})')
    return cnt


def check_ayat(html_str, issues, prefix):
    for m in re.finditer(r'<span\s+class="ay"\s+data-r="([^"]+)"[^>]*>(.*?)</span>', html_str or '', re.S):
        ref, txt = m.group(1), re.sub(r'<[^>]+>', '', m.group(2))
        r = alat.ayat_match(txt, ref)
        if r < 0:
            issues.append(f'{prefix} [AYAT] rujukan tidak sah: {ref}')
        elif r < 0.90:
            issues.append(f'{prefix} [AYAT] teks QS. {ref} hanya cocok {r:.2f} (salin dari cari.py ayat {ref})')
        nwords = len(alat.words(txt))
        if nwords >= 5:
            # Pastikan berada di dalam <p class="ayb">
            before = html_str[max(0, m.start() - 40):m.start()]
            if '<p class="ayb">' not in before:
                issues.append(f'{prefix} [AYAT] ayat QS. {ref} ({nwords} kata >= 5) wajib di baris tersendiri <p class="ayb">')


def check_common_prose(html_str, issues, prefix, tokoh_dict):
    if not html_str:
        return
    for e in tag_balance(html_str):
        issues.append(f'{prefix} [HTML] {e}')
    if re.search(r'<a\s+href="#', html_str):
        issues.append(f'{prefix} [LARANGAN] jangan pakai <a href="#...">')
    plain = re.sub(r'<[^>]+>', ' ', html_str)
    jm = JARGON_BARAT.search(plain)
    if jm:
        issues.append(f'{prefix} [GAYA] jargon akademis Barat: "{jm.group(0)}"')
    im = INTERNAL_WORD.search(plain)
    if im:
        issues.append(f'{prefix} [GAYA] istilah internal terbawa ke pembaca: "{im.group(0)}"')
    if re.search(r'\btobat\b', plain, re.I):
        issues.append(f'{prefix} [EJAAN] tulis "taubat", bukan "tobat"')
    if re.search(r'\bAl-?Quran\b|\bAlqur\'an\b', plain):
        issues.append(f'{prefix} [EJAAN] tulis "Al-Qur\'an"')
    for tm in re.finditer(r'<b\s+class="tkh"\s+data-t="([^"]+)"', html_str):
        k = tm.group(1)
        if k not in tokoh_dict:
            issues.append(f'{prefix} [TOKOH] kunci "{k}" belum ada di syarah/tokoh.json (atau tokoh-tambahan/)')
    check_ayat(html_str, issues, prefix)


def check_mt(mt_new, u_orig, issues, prefix):
    if not mt_new:
        return
    # 1. Konsonan harus 100% sama dengan data.json (hanya boleh tambah harakat Opsi B)
    s_orig = alat.strip_diac_strict(u_orig['mt'])
    s_new = alat.strip_diac_strict(mt_new)
    if s_orig != s_new:
        issues.append(f'{prefix} [MATAN] perubahan huruf/tanda baca pada mt (Opsi B hanya boleh menambah harakat)')
    # 2. Penanda <sup class="fn">n</sup> harus persis sama
    fn_orig = re.findall(r'<sup\s+class="fn">\d+</sup>', u_orig['mt'])
    fn_new = re.findall(r'<sup\s+class="fn">\d+</sup>', mt_new)
    if fn_orig != fn_new:
        issues.append(f'{prefix} [MATAN] penanda <sup class="fn"> berubah ({len(fn_orig)} vs {len(fn_new)})')
    # 3. Harakat Opsi B: harus ada harakat pada teks (terutama sabda Nabi)
    diac_cnt = len(alat.DIAC.findall(mt_new))
    if diac_cnt < 10:
        issues.append(f'{prefix} [MATAN] mt ditulis tapi harakat Opsi B terlalu sedikit ({diac_cnt})')


def check_unit(uid, tokoh_dict):
    issues = []
    U = alat.units()
    if uid not in U:
        return [f'{uid}: tidak ada di data.json'], []
    b, u = U[uid]
    bn = b['bn']
    fpath = alat.P('syarah', f'{bn:03d}', f'{uid}.json')
    if not os.path.exists(fpath):
        return [f'{uid}: berkas {fpath} belum ada'], []
    try:
        S = json.load(open(fpath, encoding='utf-8'))
    except Exception as e:
        return [f'{uid}: JSON rusak ({e})'], []

    for fk in S:
        if fk not in UNIT_FIELDS:
            issues.append(f'{uid}: field tidak dikenal "{fk}"')
    if S.get('id') != uid:
        issues.append(f'{uid}: "id" harus "{uid}"')
    if not S.get('title') or not (2 <= len(S['title'].split()) <= 10):
        issues.append(f'{uid}: title wajib 2–10 kata')

    # Cek harakat Opsi B bila mt ada (dan wajib ada untuk hadits)
    if S.get('mt'):
        check_mt(S['mt'], u, issues, uid)
    else:
        issues.append(f'{uid}: field mt (harakat Opsi B) wajib diisi')

    if not S.get('tr') or alat.text_len(S['tr']) < max(35, int(u['len'] * 0.65)):
        issues.append(f'{uid}: terjemah (tr) terlalu pendek atau kosong')

    if S.get('deg') and S['deg'] not in alat.DERAJAT:
        issues.append(f'{uid}: deg "{S["deg"]}" tidak sah (pilih: {", ".join(alat.DERAJAT)})')

    svgs = []
    for fk in ('tr', 'st', 'mf', 'sb', 'ex', 'hk', 'is', 'nt'):
        if S.get(fk):
            check_common_prose(S[fk], issues, f'{uid}.{fk}', tokoh_dict)
            svgs.extend(check_svgs(S[fk], issues, f'{uid}.{fk}'))

    # Mode khusus Muqaddimah m0
    if u['t'] == 'm':
        if alat.text_len(S.get('ex', '')) < 1400:
            issues.append(f'{uid}: ex Muqaddimah minimal 1400 huruf')
        return issues, svgs

    # Cek Tier terkunci (dilarang menurunkan tier!)
    locked = alat.tier_of(uid)
    t_rank = {'A': 3, 'B': 2, 'C': 1}
    got = S.get('tier')
    if got not in AMBANG:
        issues.append(f'{uid}: tier wajib A/B/C (terkunci: {locked})')
        got = locked
    elif t_rank[got] < t_rank[locked]:
        issues.append(f'{uid}: [TIER] dilarang menurunkan tier ({got} < terkunci {locked})')
    amb = AMBANG[got]

    # Status & Takhrij (st)
    if alat.text_len(S.get('st', '')) < amb['st']:
        issues.append(f'{uid}: st minimal {amb["st"]} huruf untuk Tier {got} (dapat {alat.text_len(S.get("st", ""))})')

    # Kosakata (mf + mfn)
    mf = S.get('mf', '')
    if mf:
        if re.search(r'<t(?:head|body)\b', mf, re.I):
            issues.append(f'{uid}.mf: dilarang <thead>/<tbody>')
        if not re.match(r'^<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>', mf.strip()):
            issues.append(f'{uid}.mf: header harus persis <table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>')
        rows = len(re.findall(r'<tr><td>', mf))
        if rows < amb['mf']:
            issues.append(f'{uid}.mf: minimal {amb["mf"]} baris kosakata untuk Tier {got} (dapat {rows})')
        if rows > amb['mf_max']:
            issues.append(f'{uid}.mf: maksimal {amb["mf_max"]} baris kosakata (dapat {rows})')
        if S.get('mfn') != rows:
            issues.append(f'{uid}.mfn: harus sama dengan jumlah baris ({rows}), bukan {S.get("mfn")}')
    else:
        issues.append(f'{uid}.mf: tabel kosakata wajib diisi')

    # Sabab wurud & alur bab (sb)
    if amb['sb'] and alat.text_len(S.get('sb', '')) < amb['sb']:
        issues.append(f'{uid}.sb: minimal {amb["sb"]} huruf untuk Tier {got} (dapat {alat.text_len(S.get("sb", ""))})')

    # Penjelasan & Istinbath (ex)
    ex = S.get('ex', '')
    if alat.text_len(ex) < amb['ex']:
        issues.append(f'{uid}.ex: minimal {amb["ex"]} huruf untuk Tier {got} (dapat {alat.text_len(ex)})')
    h4s = re.findall(r'<h4>\s*(\d+)\.', ex)
    if len(h4s) < amb['h4']:
        issues.append(f'{uid}.ex: minimal {amb["h4"]} subjudul <h4> bernomor untuk Tier {got} (dapat {len(h4s)})')

    # Peta Pendapat Madzhab (hk)
    hk = S.get('hk', '')
    if alat.text_len(hk) < amb['hk']:
        issues.append(f'{uid}.hk: minimal {amb["hk"]} huruf untuk Tier {got} (dapat {alat.text_len(hk)})')
    if amb['hk_tbl']:
        if '<div class="tbl hk"><table><tr><th>Madzhab</th><th>Pendapat</th><th>Dalil &amp; Arah Istinbath</th><th>Keterangan</th></tr>' not in hk and \
           '<div class="tbl hk"><table><tr><th>Madzhab</th><th>Pendapat</th><th>Dalil & Arah Istinbath</th><th>Keterangan</th></tr>' not in hk:
            issues.append(f'{uid}.hk: Tier A wajib memuat tabel <div class="tbl hk"> dengan header 4 kolom resmi')
        else:
            hk_rows = len(re.findall(r'<tr><td>', hk))
            if hk_rows < 4:
                issues.append(f'{uid}.hk: tabel peta madzhab Tier A minimal 4 baris (Hanafi, Maliki, Syafi\'i, Hanbali; dapat {hk_rows})')

    # Kutipan Arab terverifikasi (dalil) di seluruh ex + hk + sb + st
    dalil_cnt = sum(check_dalil(S.get(fk, ''), issues, f'{uid}.{fk}') for fk in ('st', 'sb', 'ex', 'hk', 'is'))
    if dalil_cnt < amb['dalil']:
        issues.append(f'{uid}: minimal {amb["dalil"]} kutipan <figure class="dalil"> untuk Tier {got} (dapat {dalil_cnt})')

    # Fawaid & Fikih Praktis (is)
    is_ = S.get('is', '')
    if alat.text_len(is_) < amb['is_']:
        issues.append(f'{uid}.is: minimal {amb["is_"]} huruf untuk Tier {got} (dapat {alat.text_len(is_)})')
    if got == 'A' and 'class="kasus"' not in is_ and 'class="cards"' not in is_:
        issues.append(f'{uid}.is: Tier A wajib memuat .kasus atau .cards untuk penerapan fikih praktis')

    # Miskonsepsi (nt)
    nt = S.get('nt', '')
    if amb['nt'] and not nt:
        issues.append(f'{uid}.nt: Tier A wajib memuat miskonsepsi (<section class="nb nb-k"> berisi .kr)')
    if nt:
        if 'class="nb nb-k"' not in nt or 'class="kr"' not in nt:
            issues.append(f'{uid}.nt: wajib format <section class="nb nb-k"> berisi .kr (Keliru / Yang benar)')

    return issues, svgs


def check_bab(bn, tokoh_dict, lengkap=False):
    issues = []
    BB = alat.bab()
    if bn < 0 or bn >= len(BB):
        return [f'Bab {bn}: tidak ada']
    b = BB[bn]
    fpath = alat.P('syarah', f'{bn:03d}', 'bab.json')
    if not os.path.exists(fpath):
        return [f'Bab {bn}: {fpath} belum ada']
    try:
        S = json.load(open(fpath, encoding='utf-8'))
    except Exception as e:
        return [f'Bab {bn}: JSON rusak ({e})']

    for fk in S:
        if fk not in BAB_FIELDS:
            issues.append(f'Bab {bn}: field tidak dikenal "{fk}"')
    if S.get('bn') != bn:
        issues.append(f'Bab {bn}: "bn" harus {bn}')
    if not S.get('id'):
        issues.append(f'Bab {bn}: "id" (judul terjemah bab) wajib diisi')
    intro = S.get('intro', '')
    if alat.text_len(intro) < 350:
        issues.append(f'Bab {bn}.intro: minimal 350 huruf (dapat {alat.text_len(intro)})')
    if bn > 0 and 'class="peta"' not in intro:
        issues.append(f'Bab {bn}.intro: wajib memuat <div class="peta"> untuk peta alur dalil bab')
    ks = S.get('ks', '')
    if bn > 0 and ('<ol class="ksl">' not in ks or alat.text_len(ks) < 250):
        issues.append(f'Bab {bn}.ks: wajib <ol class="ksl"> (khulashah fiqhiyyah bab, minimal 250 huruf)')

    all_svgs = []
    for fk in ('intro', 'pohon', 'ks'):
        if S.get(fk):
            check_common_prose(S[fk], issues, f'Bab {bn}.{fk}', tokoh_dict)
            all_svgs.extend(check_svgs(S[fk], issues, f'Bab {bn}.{fk}'))
            check_dalil(S[fk], issues, f'Bab {bn}.{fk}')

    if lengkap:
        para_seen = {}
        for u in b['u']:
            ui, usvgs = check_unit(u['id'], tokoh_dict)
            issues.extend(ui)
            all_svgs.extend(usvgs)
            # Anti-boilerplate antar-hadits dalam satu bab
            uf = alat.P('syarah', f'{bn:03d}', f'{u["id"]}.json')
            if os.path.exists(uf):
                try:
                    us = json.load(open(uf, encoding='utf-8'))
                    for fk in ('ex', 'hk', 'is'):
                        for pm in re.findall(r'<p>(.*?)</p>', us.get(fk, ''), re.S):
                            pt = re.sub(r'<[^>]+>', '', pm).strip()
                            if len(pt) >= 140:
                                sig = re.sub(r'\s+', ' ', pt.lower())
                                if sig in para_seen and para_seen[sig] != u['id']:
                                    issues.append(f'{u["id"]}.{fk} [BOILERPLATE] paragraf identik dengan {para_seen[sig]}')
                                else:
                                    para_seen[sig] = u['id']
                except Exception:
                    pass
        # Cek variasi SVG (hanya bila bab memakai >= 2 SVG)
        non_empty = [x for x in all_svgs if x]
        for i in range(1, len(non_empty)):
            if non_empty[i] == non_empty[i - 1]:
                issues.append(f'Bab {bn} [SVG ULANG] bentuk "{non_empty[i]}" dipakai berturut-turut')
    return issues


def check_buku(tokoh_dict):
    issues = []
    fpath = alat.P('syarah', 'buku.json')
    if not os.path.exists(fpath):
        return ['syarah/buku.json belum ada']
    S = json.load(open(fpath, encoding='utf-8'))
    for fk in S:
        if fk not in BUKU_FIELDS:
            issues.append(f'buku.json: field tidak dikenal "{fk}"')
    for fk in ('pengantar', 'biografi', 'istilah', 'peta'):
        if alat.text_len(S.get(fk, '')) < 250:
            issues.append(f'buku.json.{fk}: minimal 250 huruf')
        check_common_prose(S.get(fk, ''), issues, f'buku.{fk}', tokoh_dict)
        check_svgs(S.get(fk, ''), issues, f'buku.{fk}')
        check_dalil(S.get(fk, ''), issues, f'buku.{fk}')
    return issues


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit()
    T = alat.tokoh()
    target = a[0]
    lengkap = '--lengkap' in a
    issues = []

    if target == 'buku':
        issues = check_buku(T)
    elif target.isdigit():
        issues = check_bab(int(target), T, lengkap)
    elif '..' in target:
        m = re.fullmatch(r'h(\d+)\.\.h(\d+)', target)
        if not m:
            sys.exit('Format rentang: h1..h15')
        for n in range(int(m.group(1)), int(m.group(2)) + 1):
            ui, _ = check_unit(f'h{n}', T)
            issues.extend(ui)
    elif re.fullmatch(r'[hm]\d+', target):
        issues, _ = check_unit(target, T)
    else:
        print(__doc__); sys.exit(1)

    for e in issues:
        print('  -', e)
    print(f'TOTAL ISSUES: {len(issues)}')
    sys.exit(1 if issues else 0)


if __name__ == '__main__':
    main()
