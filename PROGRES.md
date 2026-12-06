# PROGRES Proyek Syarah *Bulughul Maram*

## Ringkasan Otomatis
<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-06 20:00 WIB_

- Hadits berterjemah: **705 / 1568** · bersyarah: **705** (Tier A: 85, B: 249, C: 371)
- `bab.json` selesai: B000, B001, B002, B003, B004, B005, B006, B007, B008, B009, B010, B011, B012, B013, B014, B015, B016, B017, B018, B019, B020, B021, B022, B023, B024, B025, B026, B027, B028, B029, B030, B031, B032, B033, B034, B035, B036, B037, B038, B039, B040, B041
- Rincian per bab: B000: 1, B001: 15, B002: 8, B003: 8, B004: 26, B005: 9, B006: 19, B007: 22, B008: 18, B009: 12, B010: 13, B011: 27, B012: 26, B013: 23, B014: 10, B015: 13, B016: 16, B017: 63, B018: 20, B019: 47, B020: 32, B021: 16, B022: 30, B023: 10, B024: 17, B025: 11, B026: 11, B027: 10, B028: 65, B029: 28, B030: 4, B031: 12, B032: 7, B033: 29, B034: 17, B035: 11
<!-- OTOMATIS:SELESAI -->

## Status Proyek
- **Fondasi repo**: selesai dibangun (2026-12-06) — sumber OpenITI (`bulugh-alfahl.txt`, `subul.txt`, `badr.txt`, `talkhis.txt`, `quran.json`), `data.json` (18 kitab, 108 bab, 1.568 hadits, 2.049 catatan al-Fahl), `subul-index.json` (1.354/1.568 = 86,4% terpeta otomatis), `tier.json` (A: 218, B: 596, C: 754), `jilid.json` (4 jilid), `alat.py`, `ambil.py`, `cari.py`, `cek_mutu.py`, `build.py`, `gabung_tokoh.py`, `template.html` & `style.css` (Biru Nilam + Emas Perunggu).
- **Tahap saat ini**: `PANDUAN.md` **DIKUNCI v1.0** (2026-12-06). **Jilid 1 (Bab 0–27) TUNTAS 100%** · **Jilid 2 (branch `jilid-2`) sedang dikerjakan**: 14/14 `bab.json` + **K03 Kitab Jenazah (Bab 28)**, **K04 Kitab Zakat (Bab 29–32)**, & **K05 Kitab Puasa (Bab 33–35)** TUNTAS (173/247 hadits).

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
- **Jilid 2 (branch `jilid-2`, progres 173/247 hadits + 14/14 `bab.json`)**:
  - **Tahap A**: seluruh 14 `bab.json` (Bab 28–41) selesai dan lulus `cek_mutu.py` (`TOTAL ISSUES: 0`).
  - **K03 Kitab Jenazah (Bab 28)**: `h533–h597` (65/65 hadits [A: 3, B: 31, C: 31]) tuntas (`cek_mutu.py 28 --lengkap` = `TOTAL ISSUES: 0`).
  - **K04 Kitab Zakat (Bab 29–32)**: `h598–h648` (51/51 hadits [A: 9, B: 21, C: 21]) tuntas (`cek_mutu.py 29..32 --lengkap` = `TOTAL ISSUES: 0`).
  - **K05 Kitab Puasa (Bab 33–35)**: `h649–h705` (57/57 hadits [A: 4, B: 24, C: 29]) tuntas (`cek_mutu.py 33..35 --lengkap` seluruhnya `TOTAL ISSUES: 0`), `build.py 33` bersih (`dist/Bulughul-Maram-2.html`, **2,93 MB**), `tokoh.json`: **636 tokoh**.
- **Langkah Berikutnya**: Kitab Haji (Bab 36–41, 74 hadits) dan verifikasi final Jilid 2.
