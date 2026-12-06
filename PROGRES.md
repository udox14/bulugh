# PROGRES Proyek Syarah *Bulughul Maram*

## Ringkasan Otomatis
<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-06 17:25 WIB_

- Hadits berterjemah: **483 / 1568** · bersyarah: **483** (Tier A: 62, B: 163, C: 258)
- `bab.json` selesai: B000, B001, B002, B003, B004, B005, B006, B007, B008, B009, B010, B011, B012, B013, B014, B015, B016, B017, B018, B019, B020, B021, B022, B023, B024, B025, B026, B027
- Rincian per bab: B000: 1, B001: 15, B002: 8, B003: 8, B004: 26, B005: 9, B006: 19, B007: 22, B008: 18, B009: 12, B010: 13, B011: 27, B012: 26, B013: 23, B014: 10, B015: 13, B016: 16, B017: 63, B018: 20, B019: 47, B020: 32, B021: 16, B022: 30, B023: 10
<!-- OTOMATIS:SELESAI -->

## Status Proyek
- **Fondasi repo**: selesai dibangun (2026-12-06) — sumber OpenITI (`bulugh-alfahl.txt`, `subul.txt`, `badr.txt`, `talkhis.txt`, `quran.json`), `data.json` (18 kitab, 108 bab, 1.568 hadits, 2.049 catatan al-Fahl), `subul-index.json` (1.354/1.568 = 86,4% terpeta otomatis), `tier.json` (A: 218, B: 596, C: 754), `jilid.json` (4 jilid), `alat.py`, `ambil.py`, `cari.py`, `cek_mutu.py`, `build.py`, `gabung_tokoh.py`, `template.html` & `style.css` (Biru Nilam + Emas Perunggu).
- **Tahap saat ini**: `PANDUAN.md` **DIKUNCI v1.0** (2026-12-06) setelah contoh kalibrasi (`buku.json`, `001/bab.json`, `h1` [A], `h11` [B], `h4` [C]) disetujui Udox. Siap eksekusi **Jilid 1** (Bab 0–27: `m0` + 529 hadits tersisa + 26 `bab.json`) dengan sub-agen paralel.

## Istilah Baku Fikih & Hadits
- **Al-Qur'an**, **taubat**, **wudhu**, **thaharah**, **najis**, **mutanajjis**, **air mutlak**, **air musta'mal**, **qullatain** (dua qullah), **hadats** (kecil/besar), **junub**, **istinbath**, **wajhud-dilalah**, **takhshish**, **nasikh-mansukh**, **mutaba'ah**, **syahid**, **'illat**, **mursal**, **mauquf**, **marfu'**.
- **Empat Madzhab**: Hanafi (Hanafiyah), Maliki (Malikiyah), Syafi'i (Syafi'iyah), Hanbali (Hanabilah).
- **Kode Takhrij Ibnu Hajar**: *as-Sab'ah* (7 imam), *as-Sittah* (6 imam), *al-Khamsah* (5 imam), *al-Arba'ah* (4 imam), *ats-Tsalatsah* (3 imam), *Muttafaqun 'alaih* (al-Bukhari & Muslim).

## Catatan Kalibrasi Tier
- **Bab 1 (*Bab al-Miyah*)**: `h5` (*qullatain*) dinaikkan dari B → **A** karena menjadi poros utama khilaf 4 madzhab dalam batas air sedikit/banyak; `h13` (*uhillat lana maitatani wa damani*) dinaikkan dari C → **B** karena menjadi kaidah besar pengecualian bangkai & darah.

## Posisi Terakhir & Langkah Berikutnya
- **Muqaddimah + Kitab Thaharah TUNTAS 100% (2026-12-06)**: Bab 0 (`m0`) dan Bab 1–10 (`h1–h150`) seluruhnya lulus `cek_mutu.py N --lengkap` (`TOTAL ISSUES: 0`).
- **Kitab Shalat — Gelombang 3A–6A tuntas (2026-12-06)**: Bab 11–23 (`h151–h483`) seluruhnya lulus `cek_mutu.py N --lengkap` (`TOTAL ISSUES: 0`) dan `build.py 1` (`dist/Bulughul-Maram-1.html`, 6,27 MB; total 483/532 hadits + `m0` + seluruh 28 `bab.json`, 422 tokoh).
- Lanjutkan **Gelombang 6B (Final Jilid 1)**: Bab 24 (`h484–h500`, 17 hadits), Bab 25 (`h501–h511`, 11 hadits), Bab 26 (`h512–h522`, 11 hadits), dan Bab 27 (`h523–h532`, 10 hadits) — total 49 hadits terakhir.
