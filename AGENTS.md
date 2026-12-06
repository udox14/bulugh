# Aturan Wajib Proyek Syarah *Bulughul Maram* (`udox14/bulugh`)

Aturan ini melengkapi `PANDUAN.md` dan `PROGRES.md` (ketiganya wajib dibaca di awal sesi). Jangan membaca `data.json`, `sumber/*.txt` utuh, atau `dist/*.html` secara langsung. Gunakan `ambil.py` dan `cari.py`.

## 1. Gerbang Mutu (Non-Negotiable)
- Setiap hadits yang ditulis atau diubah **wajib lulus** `python3 cek_mutu.py hK` (atau rentang `hA..hB`) dengan **`TOTAL ISSUES: 0`** sebelum `python3 build.py N`. Untuk pembuka bab: `python3 cek_mutu.py N`.
- Sebelum bab dinyatakan selesai: `python3 cek_mutu.py N --lengkap` → `TOTAL ISSUES: 0`, lalu `python3 build.py N` tanpa GALAT.
- `AMBANG`, `tier.json` (setelah kalibrasi bab), dan aturan SVG di `cek_mutu.py` hanya diubah atas izin Udox.

## 2. Tier Terkunci & Anti-Boilerplate
- Klasifikasi `A` / `B` / `C` mengikuti `tier.json`. **Dilarang menurunkan tier demi menghindari ambang.**
- Setiap hadits dibahas sesuai bobot nyatanya (bukan parafrase panjang-lebar atas matan, dan bukan salin-tempel paragraf antar-hadits). Untuk cabang/penguat (Tier C), fokuskan pada tambahan lafaz, *'illat*, atau hukum spesifiknya + rujuk hadits induk ("lihat hadits no. 3").
- `syarah/NNN/bab.json` ditulis sebelum hadits pertama di bab itu.

## 3. Matan (Opsi B), Terjemah, dan Derajat Hadits
- `mt` **wajib diisi** dengan harakat **Opsi B**: sabda Nabi (`<span class="hd">`) berharakat lengkap, nama sahabat/istilah rawan salah baca diberi harakat. Huruf konsonan dan penanda `<sup class="fn">n</sup>` **tidak boleh berubah satu pun** dari `data.json`.
- `tr` utuh & natural; sabda Nabi bertanda kutip; ekor takhrij & penilaian Ibnu Hajar diterjemahkan rapi.
- Status hadits (`st` dan `deg`) wajib jujur: hadits *dha'if*, *mursal*, atau *mauquf* disampaikan apa adanya merujuk penilaian Ibnu Hajar dan catatan tahqiq Dr. Mahir Yasin al-Fahl.

## 4. Kutipan Arab & Ayat Al-Qur'an
- Kotak kutipan Arab `<figure class="dalil">` **hanya** dari *Subul as-Salam*, *al-Badr at-Tamam*, atau *at-Talkhish al-Habir* (`sumber/`), disalin dari `cari.py … --baris`, diuji `cari.py cek …` (≥ 90%), dengan `<cite>` berhalaman tepat (`Subul as-Salam, 1/15`, dll.). **Dilarang mengarang kutipan Arab atau nomor halaman.**
- Ayat Al-Qur'an selalu `<span class="ay" data-r="s:a">﴿…﴾</span>` dari `cari.py ayat s:a`. Ayat ≥ 5 kata Arab wajib di baris tersendiri `<p class="ayb">…</p>`.
- Kitab syarah/fikih lain (al-Bassam, al-Fauzan, Ibnu 'Utsaimin, *Ibanat al-Ahkam*, *al-Majmu'*, *al-Mughni*, *Bidayat al-Mujtahid*, dll.): parafrase Indonesia dengan atribusi, tanpa kutipan Arab & tanpa nomor halaman.

## 5. Sikap Fikih (Netral-Deskriptif 4 Madzhab)
- Paparkan pendapat **Hanafi, Maliki, Syafi'i, dan Hanbali** secara adil, jernih, dan objektif lengkap dengan dalil serta arah *istinbath*-nya — tanpa memaksakan satu tarjih tunggal.
- Pandangan ash-Shan'ani atau jumhur dicatat sebagai pendapat ulama tersebut; sertakan catatan praktik umum di Indonesia bila relevan.

## 6. Visual & SVG (Opsional, Jangan Memaksakan!)
- **SVG TIDAK wajib di setiap hadits.** Gunakan hanya bila benar-benar memperjelas konsep fikih (pembagian air, batas waktu shalat, kadar zakat, alur manasik, faraidh, skema syarat/dalil).
- Bila memakai `<svg>`, wajib `data-bentuk` dari KATALOG, kelas resmi `sv-*`, tanpa `#hex`, bukan kotak monoton, dan bentuk yang sama tidak berturut-turut dalam satu bab.

## 7. Gaya Bahasa, Tokoh, dan Larangan
- Bahasa Indonesia hangat, jernih, natural — **tanpa jargon akademis Barat**, **tanpa kata internal** (`unit ini`, `halaman ini`, kode `hN` mentah).
- Ejaan baku: **Al-Qur'an**, **taubat**, transliterasi gaya seri (`PANDUAN.md` §8).
- Tabel `mf`: persis `<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>…` tanpa `<thead>`/`<tbody>`; `mfn` = jumlah baris data.
- Tabel `hk` (Tier A wajib): `<div class="tbl hk"><table><tr><th>Madzhab</th><th>Pendapat</th><th>Dalil &amp; Arah Istinbath</th><th>Keterangan</th></tr>…</table></div>`.
- Tokoh: `<b class="tkh" data-t="Kunci">` pada penyebutan pertama tiap bahasan; kunci wajib ada di `syarah/tokoh.json` (atau `syarah/tokoh-tambahan/*.json` saat paralel; digabung lewat `gabung_tokoh.py`).
- Larangan keras: `<a href="#...">`, mengubah `data.json` dengan tangan, menyalin penuh teks syarah ke HTML pembaca.
