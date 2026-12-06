# PROGRES Proyek Syarah *Bulughul Maram*

## Ringkasan Otomatis
<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-06 20:42 WIB_

- Hadits berterjemah: **779 / 1568** · bersyarah: **779** (Tier A: 98, B: 276, C: 405)
- `bab.json` selesai: B000, B001, B002, B003, B004, B005, B006, B007, B008, B009, B010, B011, B012, B013, B014, B015, B016, B017, B018, B019, B020, B021, B022, B023, B024, B025, B026, B027, B028, B029, B030, B031, B032, B033, B034, B035, B036, B037, B038, B039, B040, B041
- Rincian per bab: B000: 1, B001: 15, B002: 8, B003: 8, B004: 26, B005: 9, B006: 19, B007: 22, B008: 18, B009: 12, B010: 13, B011: 27, B012: 26, B013: 23, B014: 10, B015: 13, B016: 16, B017: 63, B018: 20, B019: 47, B020: 32, B021: 16, B022: 30, B023: 10, B024: 17, B025: 11, B026: 11, B027: 10, B028: 65, B029: 28, B030: 4, B031: 12, B032: 7, B033: 29, B034: 17, B035: 11, B036: 14, B037: 5, B038: 1, B039: 14, B040: 37, B041: 3
<!-- OTOMATIS:SELESAI -->

## Status Proyek
- **Fondasi repo**: selesai dibangun (2026-12-06) — sumber OpenITI (`bulugh-alfahl.txt`, `subul.txt`, `badr.txt`, `talkhis.txt`, `quran.json`), `data.json` (18 kitab, 108 bab, 1.568 hadits, 2.049 catatan al-Fahl), `subul-index.json` (1.354/1.568 = 86,4% terpeta otomatis), `tier.json` (A: 218, B: 596, C: 754), `jilid.json` (4 jilid), `alat.py`, `ambil.py`, `cari.py`, `cek_mutu.py`, `build.py`, `gabung_tokoh.py`, `template.html` & `style.css` (Biru Nilam + Emas Perunggu).
- **Tahap saat ini**: `PANDUAN.md` **DIKUNCI v1.0** (2026-12-06). **Jilid 1 (Bab 0–27) TUNTAS 100%** · **Jilid 2 (Bab 28–41, branch `jilid-2`) TUNTAS 100%** (247/247 hadits + 14/14 `bab.json`).

## Istilah Baku Fikih & Hadits
- **Al-Qur'an**, **taubat**, **wudhu**, **thaharah**, **najis**, **mutanajjis**, **air mutlak**, **air musta'mal**, **qullatain** (dua qullah), **hadats** (kecil/besar), **junub**, **istinbath**, **wajhud-dilalah**, **takhshish**, **nasikh-mansukh**, **mutaba'ah**, **syahid**, **'illat**, **mursal**, **mauquf**, **marfu'**.
- **Empat Madzhab**: Hanafi (Hanafiyah), Maliki (Malikiyah), Syafi'i (Syafi'iyah), Hanbali (Hanabilah).
- **Kode Takhrij Ibnu Hajar**: *as-Sab'ah* (7 imam), *as-Sittah* (6 imam), *al-Khamsah* (5 imam), *al-Arba'ah* (4 imam), *ats-Tsalatsah* (3 imam), *Muttafaqun 'alaih* (al-Bukhari & Muslim).

## Catatan Kalibrasi Tier
- **Bab 1 (*Bab al-Miyah*)**: `h5` (*qullatain*) dinaikkan dari B → **A** karena menjadi poros utama khilaf 4 madzhab dalam batas air sedikit/banyak; `h13` (*uhillat lana maitatani wa damani*) dinaikkan dari C → **B** karena menjadi kaidah besar pengecualian bangkai & darah.

## Posisi Terakhir & Langkah Berikutnya
- **Jilid 1 TUNTAS 100% (2026-12-06)**:
  - **Muqaddimah (Bab 0)**: `m0` + `000/bab.json` (1/1).
  - **Kitab Thaharah (Bab 1–10)**: `h1–h150` + 10 `bab.json` (150/150).
  - **Kitab Shalat (Bab 11–27)**: `h151–h532` + 17 `bab.json` (382/382).
  - **Gerbang Mutu & Build**: `cek_mutu.py buku`, `cek_mutu.py m0`, dan `cek_mutu.py 0..27 --lengkap` seluruhnya **`TOTAL ISSUES: 0`**; `build.py` bersih tanpa GALAT (`dist/Bulughul-Maram-1.html`, **6,79 MB**; 532/532 hadits [A: 69, B: 173, C: 290] + `m0` + 28/28 `bab.json` + **454 tokoh** di `syarah/tokoh.json`).
- **Jilid 2 TUNTAS 100% (2026-12-06, branch `jilid-2`)**:
  - **K03 Kitab Jenazah (Bab 28)**: `h533–h597` + `028/bab.json` (65/65 hadits [A: 3, B: 31, C: 31]).
  - **K04 Kitab Zakat (Bab 29–32)**: `h598–h648` + 4 `bab.json` (51/51 hadits [A: 9, B: 21, C: 21]).
  - **K05 Kitab Puasa (Bab 33–35)**: `h649–h705` + 3 `bab.json` (57/57 hadits [A: 4, B: 24, C: 29]).
  - **K06 Kitab Haji (Bab 36–41)**: `h706–h779` + 6 `bab.json` (74/74 hadits [A: 13, B: 27, C: 34]).
  - **Gerbang Mutu & Build**: `cek_mutu.py 28..41 --lengkap` seluruh 14 bab **`TOTAL ISSUES: 0`**; `build.py 40` bersih tanpa GALAT (`dist/Bulughul-Maram-2.html`, **4,03 MB** [< 10 MB]; 247/247 hadits Jilid 2 [A: 29, B: 103, C: 115] + 14/14 `bab.json` + **692 tokoh** di `syarah/tokoh.json`).
- **Langkah Berikutnya**: Penggabungan branch `jilid-2` bersama `jilid-3` dan `jilid-4` ke `main`.
