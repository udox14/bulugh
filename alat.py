#!/usr/bin/env python3
"""Pustaka bersama untuk ambil.py, cari.py, cek_mutu.py, build.py. Tidak dijalankan langsung."""
import collections, difflib, glob, json, os, re
try:
    import sys; sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

ROOT = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(ROOT, *a)

# ------------------------------------------------------------------ kerangka
_J = None
def data():
    global _J
    if _J is None:
        _J = json.load(open(P('data.json'), encoding='utf-8'))
    return _J

def kitab():
    return data()['KITAB']

def bab():
    return data()['BAB']

def units():
    """{uid: (bab, unit)}"""
    return {u['id']: (b, u) for b in bab() for u in b['u']}

def order():
    return [u['id'] for b in bab() for u in b['u']]

_T = None
def tiers():
    global _T
    if _T is None:
        f = P('tier.json')
        _T = json.load(open(f, encoding='utf-8')).get('tier', {}) if os.path.exists(f) else {}
    return _T

def tier_of(uid):
    return tiers().get(uid, 'B')

_SI = None
def subul_index():
    global _SI
    if _SI is None:
        f = P('sumber', 'subul-index.json')
        _SI = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
    return _SI

def plain(h):
    h = re.sub(r'<sup class="fn">(\d+)</sup>', r' [\1]', h or '')
    h = re.sub(r'</p>\s*<p[^>]*>', '\n  ', h)
    return re.sub(r'<[^>]+>', '', h).strip()

def text_len(h):
    return len(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h or '')).strip())

# ------------------------------------------------------------------ normalisasi Arab
DIAC = re.compile(r'[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]')
WORD = re.compile(r'[ء-يٱ\u064B-\u065F\u0670\u06D6-\u06ED\u0640]+')

def nw(w, alif=True):
    """Normalisasi satu kata: tanpa harakat/tanda mushaf, hamzah & alif disatukan, ى=ي, ة=ه."""
    w = DIAC.sub('', w)
    w = re.sub('[أإآٱ]', 'ا', w)
    w = w.replace('ى', 'ي').replace('ة', 'ه').replace('ؤ', 'و').replace('ئ', 'ي').replace('ء', '')
    w = re.sub(r'[^ء-ي]', '', w)
    if not alif:
        w = w.replace('ا', '').replace('و', '').replace('ي', '')
    return w

def words(t, alif=True):
    return [x for x in (nw(m, alif) for m in WORD.findall(t or '')) if x]

def strip_diac_strict(t):
    """Hapus harakat & tatwil saja (untuk memeriksa Opsi B pada mt agar konsonan tidak berubah)."""
    t = re.sub(r'<[^>]+>', '', t or '')
    t = DIAC.sub('', t)
    t = re.sub(r'\s+', ' ', t).strip()
    return t

# ------------------------------------------------------------------ Al-Qur'an (sumber/quran.json)
_Q = None
def quran():
    global _Q
    if _Q is None:
        _Q = json.load(open(P('sumber', 'quran.json'), encoding='utf-8'))
        _Q['_w'] = {k: words(v, False) for k, v in _Q['ayat'].items()}
    return _Q

def surah_name(s):
    Q = quran()
    return Q['surah'][int(s) - 1]['lat']

def ayat_ref_parse(r):
    m = re.fullmatch(r'(\d{1,3}):(\d{1,3})(?:-(\d{1,3}))?', (r or '').strip())
    if not m:
        return []
    s, a, b = int(m.group(1)), int(m.group(2)), int(m.group(3) or m.group(2))
    return [f'{s}:{i}' for i in range(a, b + 1)]

def ayat_match(text, ref):
    keys = ayat_ref_parse(ref)
    if not keys or not all(k in quran()['ayat'] for k in keys):
        return -1
    src = [w for k in keys for w in quran()['_w'][k]]
    qw = words(text, False)
    if not qw:
        return 0
    sm = difflib.SequenceMatcher(None, qw, src, autojunk=False)
    return sum(b.size for b in sm.get_matching_blocks()) / len(qw)

def cari_ayat(text, n=5):
    Q = quran(); qw = words(text, False)
    if len(qw) < 2:
        return []
    first = qw[:3]
    res = []
    for k, aw in Q['_w'].items():
        if not any(w in aw for w in first):
            continue
        sm = difflib.SequenceMatcher(None, qw, aw, autojunk=False)
        r = sum(b.size for b in sm.get_matching_blocks()) / len(qw)
        if r >= 0.6:
            res.append((r, k))
    res.sort(key=lambda x: (-x[0], [int(z) for z in x[1].split(':')]))
    return res[:n]

# ------------------------------------------------------------------ Kitab syarah/pembanding di sumber/
BANDING = {
    'subul': {
        'file': 'subul.txt',
        'nama': 'Subul as-Salam',
        'pengarang': 'ash-Shan\'ani (w. 1182 H)',
        'cite': 'Subul as-Salam',
        'mulai': 62,
        'larang': [],
    },
    'badr': {
        'file': 'badr.txt',
        'nama': 'al-Badr at-Tamam',
        'pengarang': 'al-Qadhi al-Husain al-Maghribi (w. 1119 H)',
        'cite': 'al-Badr at-Tamam',
        'mulai': 70,
        'larang': [(65445, 65460)],
    },
    'talkhis': {
        'file': 'talkhis.txt',
        'nama': 'at-Talkhish al-Habir',
        'pengarang': 'Ibnu Hajar al-\'Asqalani (w. 852 H)',
        'cite': 'at-Talkhish al-Habir',
        'mulai': 59,
        'larang': [],
    },
}

_B = {}
def banding(key):
    if key in _B:
        return _B[key]
    cfg = BANDING[key]
    L = open(P('sumber', cfg['file']), encoding='utf-8').read().splitlines()
    marks = []
    for i, l in enumerate(L):
        m = re.search(r'PageV(\d+)P(\d+)', l)
        if m:
            marks.append((i, f'{int(m.group(1))}/{int(m.group(2))}'))
    PG = [''] * len(L)
    j = 0
    for i in range(len(L)):
        while j < len(marks) and marks[j][0] < i:
            j += 1
        PG[i] = marks[j][1] if j < len(marks) else ''
    bad = lambda i: i < cfg['mulai'] or any(a <= i < b for a, b in cfg['larang'])
    W, LN = [], []
    for i, l in enumerate(L):
        if bad(i) or l.startswith('#META'):
            continue
        cleaned = re.sub(r'PageV\d+P\d+|\bms\d+\b|\(¬\d+\)', ' ', l)
        for m in WORD.findall(cleaned):
            x = nw(m)
            if x:
                W.append(x); LN.append(i)
    G = collections.defaultdict(list)
    for i in range(len(W) - 4):
        G[tuple(W[i:i + 4])].append(i)
    H = [(i, re.sub(r'^###\s*\|+\s*(?:AUTO\s+|CHECK\s+)?|\bms\d+\b', '', l).strip())
         for i, l in enumerate(L) if l.startswith('### |') and not bad(i)]
    _B[key] = dict(L=L, PG=PG, W=W, LN=LN, G=G, H=H, cfg=cfg, bad=bad)
    return _B[key]

def bersih(l):
    l = re.sub(r'^(~~|# |###\s*[|$]+\s*(?:AUTO\s+|CHECK\s+)?)', '', l)
    l = re.sub(r'\s*\bms\d+\b\s*', ' ', l)
    l = re.sub(r'\(¬\d+\)', '', l)
    return l

def cocok_kutipan(key, q):
    """Cocokkan kutipan Arab ke sumber syarah/pembanding. -> (rasio, [halaman])"""
    B = banding(key)
    qw = words(q)
    if len(qw) < 4:
        return 0.0, []
    best, seen = (0.0, None), set()
    for off in range(0, len(qw) - 3):
        for p in B['G'].get(tuple(qw[off:off + 4]), [])[:400]:
            s = max(0, p - off)
            if s in seen:
                continue
            seen.add(s)
            sm = difflib.SequenceMatcher(None, qw, B['W'][s:s + len(qw) + 4], autojunk=False)
            r = sum(b.size for b in sm.get_matching_blocks()) / len(qw)
            if r > best[0]:
                best = (r, s)
        if best[0] >= 0.98:
            break
    if best[1] is None:
        return 0.0, []
    s = best[1]
    pages = sorted({B['PG'][B['LN'][i]] for i in range(s, min(len(B['LN']), s + len(qw))) if B['PG'][B['LN'][i]]},
                   key=lambda x: tuple(int(z) for z in x.split('/')))
    return best[0], pages

# ------------------------------------------------------------------ tokoh (sahabat, imam hadits, imam madzhab, ulama)
def tokoh():
    f = P('syarah', 'tokoh.json')
    T = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
    for g in sorted(glob.glob(P('syarah', 'tokoh-tambahan', '*.json'))):
        try:
            for k, v in json.load(open(g, encoding='utf-8')).items():
                T.setdefault(k, v)
        except Exception:
            pass
    return T

# ------------------------------------------------------------------ label derajat
DERAJAT = {
    'sh': 'Shahih',
    'hs': 'Hasan',
    'df': "Dha'if",
    'mq': 'Mauquf',
    'kh': 'Diperselisihkan',
    'tq': 'Lihat Takhrij',
}
