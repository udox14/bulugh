# PROGRES Proyek Syarah *Bulughul Maram*

## Ringkasan Otomatis
<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-06 21:08 WIB_

- Hadits berterjemah: **944 / 1568** · bersyarah: **944** (Tier A: 134, B: 335, C: 475)
- `bab.json` selesai: B000, B001, B002, B003, B004, B005, B006, B007, B008, B009, B010, B011, B012, B013, B014, B015, B016, B017, B018, B019, B020, B021, B022, B023, B024, B025, B026, B027, B079, B080, B081, B082, B083, B084, B085, B086, B087, B088, B089, B090, B091, B092, B093, B094, B095, B096, B097, B098, B099, B100, B101, B102, B103, B104, B105, B106, B107
- Rincian per bab: B000: 1, B001: 15, B002: 8, B003: 8, B004: 26, B005: 9, B006: 19, B007: 22, B008: 18, B009: 12, B010: 13, B011: 27, B012: 26, B013: 23, B014: 10, B015: 13, B016: 16, B017: 63, B018: 20, B019: 47, B020: 32, B021: 16, B022: 30, B023: 10, B024: 17, B025: 11, B026: 11, B027: 10, B079: 19, B080: 13, B081: 2, B082: 6, B083: 7, B084: 18, B085: 5, B086: 13, B087: 12, B088: 6, B089: 48, B090: 8, B091: 5, B092: 13, B093: 14, B094: 9, B095: 5, B096: 23, B097: 17, B098: 9, B099: 10, B100: 12, B101: 7, B102: 16, B103: 14, B104: 11, B105: 40, B106: 19, B107: 31
<!-- OTOMATIS:SELESAI -->

## Status Proyek
- **Fondasi repo**: selesai dibangun (2026-12-06) — sumber OpenITI (`bulugh-alfahl.txt`, `subul.txt`, `badr.txt`, `talkhis.txt`, `quran.json`), `data.json` (18 kitab, 108 bab, 1.568 hadits, 2.049 catatan al-Fahl), `subul-index.json` (1.354/1.568 = 86,4% terpeta otomatis), `tier.json` (A: 218, B: 596, C: 754), `jilid.json` (4 jilid), `alat.py`, `ambil.py`, `cari.py`, `cek_mutu.py`, `build.py`, `gabung_tokoh.py`, `template.html` & `style.css` (Biru Nilam + Emas Perunggu).
- **Tahap saat ini**: `PANDUAN.md` **DIKUNCI v1.0** (2026-12-06). **Jilid 1 (Bab 0–27) TUNTAS 100%** — siap lanjut ke **Jilid 2** (Bab 28–41: Kitab Jenazah, Zakat, Puasa, dan Haji).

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
- **Jilid 4 TUNTAS 100% (branch `jilid-4`, 2026-12-06)**:
  - **Seluruh `bab.json` Bab 79–107**: **29 / 29 selesai** (`cek_mutu.py 79..107` seluruhnya `TOTAL ISSUES: 0`).
  - **Gelombang 1 — K10 Kitab Jinayat (Bab 79–83)**: `h1157–h1203` (**47/47 hadits tuntas**, `cek_mutu.py 79..83 --lengkap` seluruhnya `TOTAL ISSUES: 0`).
  - **Gelombang 2 — K11 Kitab Hudud (Bab 84–88)**: `h1204–h1257` (**54/54 hadits tuntas**, `cek_mutu.py 84..88 --lengkap` seluruhnya `TOTAL ISSUES: 0`).
  - **Gelombang 3 — K12 Kitab Jihad (Bab 89–91)**: `h1258–h1318` (**61/61 hadits tuntas**, `cek_mutu.py 89..91 --lengkap` seluruhnya `TOTAL ISSUES: 0`).
  - **Gelombang 4 — K13 Makanan & Sembelihan + K14 Sumpah & Nazar (Bab 92–96)**: `h1319–h1382` (**64/64 hadits tuntas**, `cek_mutu.py 92..96 --lengkap` seluruhnya `TOTAL ISSUES: 0`).
  - **Gelombang 5 — K15 Peradilan & Kesaksian + K16 Pembebasan Budak (Bab 97–101)**: `h1383–h1437` (**55/55 hadits tuntas**, `cek_mutu.py 97..101 --lengkap` seluruhnya `TOTAL ISSUES: 0`).
  - **Gelombang 6 — K17 Kitab al-Jami' Bagian I (Bab 102–104)**: `h1438–h1478` (**41/41 hadits tuntas**, `cek_mutu.py 102..104 --lengkap` seluruhnya `TOTAL ISSUES: 0`).
  - **Gelombang 7 — K17 Kitab al-Jami' Bagian II (Bab 105–106)**: `h1479–h1537` (**59/59 hadits tuntas**, `cek_mutu.py 105..106 --lengkap` seluruhnya `TOTAL ISSUES: 0`).
  - **Gelombang 8 (Pamungkas) — K17 Kitab al-Jami' Bagian III (Bab 107: Dzikir & Doa)**: `h1538–h1568` (**31/31 hadits tuntas**, `cek_mutu.py 107 --lengkap` → `TOTAL ISSUES: 0`).
  - **Verifikasi Akhir & Build Jilid 4**: `cek_mutu.py 79..107 --lengkap` seluruh 29 bab **`TOTAL ISSUES: 0`**; `build.py 107` bersih tanpa GALAT (`dist/Bulughul-Maram-4.html`, **6,09 MB** [< 10 MB]; **412/412 hadits** [A: 65, B: 162, C: 185] + **29/29 `bab.json`** + **682 tokoh** di `syarah/tokoh.json`; `syarah/tokoh-tambahan/` kosong/bersih). Siap digabungkan (*merge*) ke `main` bersama branch Jilid 2 & Jilid 3.
