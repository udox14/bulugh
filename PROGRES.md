# PROGRES Proyek Syarah *Bulughul Maram*

## Ringkasan Otomatis
<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-06 21:12 WIB_

- Hadits berterjemah: **909 / 1568** · bersyarah: **909** (Tier A: 125, B: 331, C: 453)
- `bab.json` selesai: B000, B001, B002, B003, B004, B005, B006, B007, B008, B009, B010, B011, B012, B013, B014, B015, B016, B017, B018, B019, B020, B021, B022, B023, B024, B025, B026, B027, B042, B043, B044, B045, B046, B047, B048, B049, B050, B051, B052, B053, B054, B055, B056, B057, B058, B059, B060, B061, B062, B063, B064, B065, B066, B067, B068, B069, B070, B071, B072, B073, B074, B075, B076, B077, B078
- Rincian per bab: B000: 1, B001: 15, B002: 8, B003: 8, B004: 26, B005: 9, B006: 19, B007: 22, B008: 18, B009: 12, B010: 13, B011: 27, B012: 26, B013: 23, B014: 10, B015: 13, B016: 16, B017: 63, B018: 20, B019: 47, B020: 32, B021: 16, B022: 30, B023: 10, B024: 17, B025: 11, B026: 11, B027: 10, B042: 44, B043: 4, B044: 18, B045: 7, B046: 10, B047: 8, B048: 4, B049: 4, B050: 8, B051: 1, B052: 5, B053: 6, B054: 5, B055: 1, B056: 9, B057: 10, B058: 3, B059: 11, B060: 6, B061: 13, B062: 8, B063: 1, B064: 35, B065: 11, B066: 14, B067: 11, B068: 17, B069: 10, B070: 4, B071: 17, B072: 2, B073: 6, B074: 9, B075: 24, B076: 11, B077: 13, B078: 7
<!-- OTOMATIS:SELESAI -->

## Status Proyek
- **Fondasi repo**: selesai dibangun (2026-12-06) — sumber OpenITI (`bulugh-alfahl.txt`, `subul.txt`, `badr.txt`, `talkhis.txt`, `quran.json`), `data.json` (18 kitab, 108 bab, 1.568 hadits, 2.049 catatan al-Fahl), `subul-index.json` (1.354/1.568 = 86,4% terpeta otomatis), `tier.json` (A: 218, B: 596, C: 754), `jilid.json` (4 jilid), `alat.py`, `ambil.py`, `cari.py`, `cek_mutu.py`, `build.py`, `gabung_tokoh.py`, `template.html` & `style.css` (Biru Nilam + Emas Perunggu).
- **Tahap saat ini**: `PANDUAN.md` **DIKUNCI v1.0** (2026-12-06). **Jilid 1 (Bab 0–27) & Jilid 3 (Bab 42–78) TUNTAS 100%** — tersisa **Jilid 2** (Bab 28–41) dan **Jilid 4** (Bab 79–107).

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
  - **Gerbang Mutu & Build**: `cek_mutu.py buku`, `cek_mutu.py m0`, dan `cek_mutu.py 0..27 --lengkap` seluruhnya **`TOTAL ISSUES: 0`**; `build.py` bersih tanpa GALAT (`dist/Bulughul-Maram-1.html`, **6,79 MB**; 532/532 hadits [A: 69, B: 173, C: 290] + `m0` + 28/28 `bab.json`).
- **Jilid 3 TUNTAS 100% (2026-12-06)**:
  - **Kitab Jual Beli & Muamalah (Bab 42–63)**: `h780–h965` + 22 `bab.json` (186/186).
  - **Kitab Nikah (Bab 64–70)**: `h966–h1067` + 7 `bab.json` (102/102).
  - **Kitab Talak & Urusan Rumah Tangga (Bab 71–78)**: `h1068–h1156` + 8 `bab.json` (89/89).
  - **Gerbang Mutu & Build**: `cek_mutu.py 42..78 --lengkap` seluruhnya **`TOTAL ISSUES: 0`**; `build.py` bersih tanpa GALAT (`dist/Bulughul-Maram-3.html`, **6,21 MB**; 377/377 hadits [A: 56, B: 158, C: 163] + 37/37 `bab.json` + **795 tokoh** di `syarah/tokoh.json`).
- **Langkah Berikutnya**: Eksekusi **Jilid 2** (Bab 28–41: Kitab Jenazah, Zakat, Puasa, dan Haji) dan **Jilid 4** (Bab 79–107).
