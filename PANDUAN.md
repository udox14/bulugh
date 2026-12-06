# PANDUAN Syarah *Bulughul Maram min Adillat al-Ahkam*

> **Status: DIKUNCI v1.0 (2026-12-06).** Contoh kalibrasi (`syarah/buku.json`, `syarah/001/bab.json`, `h1.json` [A], `h11.json` [B], `h4.json` [C]) disetujui Udox. Ubah panduan ini hanya bila Udox minta.

## 1. Tujuan & Sikap Ilmiah

Buku digital *Bulughul Maram min Adillat al-Ahkam* karya al-Hafizh Ibnu Hajar al-'Asqalani (w. 852 H) untuk pembaca web Maktabah: matan berharakat Opsi B, terjemah utuh, bedah status & takhrij hadits, istinbath hukum fikih, dan pemetaan 4 madzhab secara **netral-deskriptif**, ramah untuk santri, guru madrasah, dan masyarakat umum.

Prinsip sikap ilmiah:
- **Netral-deskriptif terhadap khilaf madzhab**: paparkan pendapat Hanafi, Maliki, Syafi'i, dan Hanbali secara utuh, adil, dan berimbang lengkap dengan dalil serta arah istinbath masing-masing — **tanpa memaksakan satu tarjih tunggal**.
- Bila ash-Shan'ani (*Subul as-Salam*), al-Maghribi (*al-Badr at-Tamam*), atau jumhur ulama memiliki pilihan khusus, catat secara objektif sebagai pandangan ulama tersebut ("ash-Shan'ani cenderung memilih…").
- Untuk konteks pembaca Indonesia, beri catatan ringan dan adil mengenai praktik yang lazim diamalkan di Nusantara (mayoritas bermadzhab Syafi'i) tanpa meremehkan madzhab lain.
- **Jujur terhadap derajat hadits**: Ibnu Hajar sengaja memasukkan hadits *dha'if*, *mursal*, atau *mauquf* yang sering dijadikan hujjah oleh sebagian fuqaha. Status hadits wajib disampaikan terang-terangan merujuk penilaian Ibnu Hajar dan catatan tahqiq Dr. Mahir Yasin al-Fahl.

## 2. Struktur Folder `udox14/bulugh`

| Berkas | Fungsi | Diubah? |
|---|---|---|
| `PANDUAN.md` | aturan utama proyek | hanya bila Udox minta (setelah dikunci) |
| `AGENTS.md` | aturan wajib ringkas (gerbang mutu & larangan) | hanya bila Udox minta |
| `PROGRES.md` | status, istilah baku, catatan antar-sesi | **ya, tiap akhir sesi** |
| `data.json` | kerangka: 18 kitab (Muqaddimah + 17 Kitab), 108 bab, 1.568 hadits + 2.049 catatan al-Fahl | jangan (hasil `sumber/parse.py`) |
| `tier.json` | klasifikasi Tier A/B/C terkunci untuk 1.568 hadits | hanya saat kalibrasi awal bab; **dilarang diturunkan** |
| `syarah/buku.json` | pengantar kitab, biografi Ibnu Hajar, kamus kode takhrij, peta 17 kitab | ya, sekali |
| `syarah/tokoh.json` | daftar sahabat, imam hadits, imam madzhab, dan ulama untuk popup `<b class="tkh">` | **ya, bertambah** |
| `syarah/tokoh-tambahan/*.json` | tokoh baru per paket saat kerja paralel; digabung oleh `gabung_tokoh.py` | ya (saat paralel) |
| `syarah/NNN/bab.json` | halaman pembuka Bab N (pengantar, alur dalil `.peta`, khulashah fiqhiyyah `ks`) | **ya** |
| `syarah/NNN/hK.json` | syarah satu hadits (`m0.json` di `000/` untuk Muqaddimah) | **ya, ini kerja utamanya** |
| `alat.py`, `ambil.py`, `cari.py`, `cek_mutu.py`, `build.py`, `gabung_tokoh.py` | perkakas kerja & gerbang mutu | hanya bila perbaikan teknis |
| `template.html`, `style.css` | pembaca HTML tema **Biru Nilam + Emas Perunggu** (terang & gelap) | hanya bila perlu fitur baru |
| `jilid.json` | 4 jilid HTML seimbang & utuh per Kitab | hanya bila jilid mendekati 10 MB |
| `sumber/` | `bulugh-alfahl.txt`, `subul.txt`, `badr.txt`, `talkhis.txt`, `quran.json`, `koreksi.json`, `subul-index.json`, `parse.py`, `index_subul.py` | tidak (kecuali `koreksi.json`) |

## 3. Alur Kerja Satu Sesi

1. Baca `PANDUAN.md`, `AGENTS.md`, dan `PROGRES.md`. **Jangan** baca `data.json`, `sumber/*.txt` utuh, atau `dist/*.html` secara langsung.
2. `python3 ambil.py N` → peta Bab N (daftar hadits, tier terkunci, derajat awal, rentang *Subulus Salam*).
3. Sebelum hadits pertama di Bab N, tulis `syarah/NNN/bab.json` lalu uji `python3 cek_mutu.py N`.
4. Untuk setiap hadits `hK`:
   - `python3 ambil.py hK --subul` (lihat matan, catatan kaki al-Fahl, dan syarah *Subulus Salam*).
   - Bila butuh salinan HTML matan untuk menyusun harakat Opsi B: `python3 ambil.py hK --html`.
   - Bila perlu rincian khilaf 4 madzhab atau takhrij tambahan: `python3 cari.py badr "frasa"` / `python3 cari.py talkhis "frasa"`, lalu baca dengan `--baris A..B`.
   - Ambil ayat Al-Qur'an lewat `python3 cari.py ayat s:a`.
   - Uji kutipan Arab sebelum dipasang di `<figure class="dalil">`: `python3 cari.py cek subul "…"` (atau `badr` / `talkhis`).
5. Tulis `syarah/NNN/hK.json` → uji `python3 cek_mutu.py hK` hingga **`TOTAL ISSUES: 0`**.
6. Setelah satu bab tuntas: `python3 cek_mutu.py N --lengkap` → `TOTAL ISSUES: 0`, lalu `python3 build.py N` tanpa GALAT.
7. Perbarui `PROGRES.md`, commit, dan push.

## 4. Format Berkas Syarah

### `syarah/NNN/hK.json`
```json
{
  "id": "h1",
  "title": "Kesucian Air Laut dan Kehalalan Bangkainya",
  "tier": "A",
  "deg": "sh",
  "mt": "<p>عَنْ أَبِي هُرَيْرَةَ ... <span class=\"hd\">«هُوَ الطَّهُورُ مَاؤُهُ الْحِلُّ مَيْتَتُهُ»</span> ... <sup class=\"fn\">1</sup> ...</p>",
  "tr": "<p>Dari Abu Hurairah radhiyallahu 'anhu ...</p>",
  "st": "<p>...</p>",
  "mf": "<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>...</table>",
  "mfn": 5,
  "sb": "<p>...</p>",
  "ex": "<h4>1. ...</h4><p>...</p><figure class=\"dalil\">...</figure>",
  "hk": "<div class=\"tbl hk\"><table><tr><th>Madzhab</th><th>Pendapat</th><th>Dalil &amp; Arah Istinbath</th><th>Keterangan</th></tr>...</table></div><p>...</p>",
  "is": "<p>...</p><div class=\"kasus\"><b>Contoh kasus</b><p>...</p></div>",
  "nt": "<section class=\"nb nb-k\"><h5>Kekeliruan yang sering terjadi</h5><div class=\"kr\"><div class=\"k-x\"><span class=\"tag\">Keliru</span><p>...</p></div><div class=\"k-b\"><span class=\"tag\">Yang benar</span><p>...</p></div></div></section>",
  "catatan": "opsional, tidak tampil ke pembaca"
}
```

| Field | Tampil sebagai | Keterangan |
|---|---|---|
| `title` | Judul tema hadits | 2–10 kata |
| `tier` | *(internal, tidak tampil)* | `A` / `B` / `C` — harus sesuai `tier.json` (boleh dinaikkan bila perlu, **dilarang diturunkan**) |
| `deg` | Badge derajat | Opsional menimpa tebakan awal: `sh` Shahih · `hs` Hasan · `df` Dha'if · `mq` Mauquf · `kh` Diperselisihkan · `tq` Lihat Takhrij |
| `mt` | Matan Hadits | **Wajib harakat Opsi B**: sabda Nabi (`<span class="hd">`) berharakat lengkap, nama sahabat/lafaz rawan salah baca berharakat; konsonan dan `<sup class="fn">n</sup>` **wajib 100% utuh** sama dengan `data.json` |
| `tr` | Terjemah | Utuh & mengalir; sabda Nabi bertanda kutip; keterangan takhrij/penilaian Ibnu Hajar di ekor matan ikut diterjemahkan rapi |
| `st` | Status & Takhrij | Penjelasan ringkas kode takhrij Ibnu Hajar (*al-Arba'ah*, dll.), penilaian beliau, dan catatan tahqiq al-Fahl (*'illat* bila dha'if) |
| `mf` + `mfn` | Kosakata | Tabel 3 kolom (`Lafaz \| Arti \| Keterangan`) tanpa `<thead>`/`<tbody>`; default tertutup |
| `sb` | Konteks & Alur Bab | Sabab wurud (bila ada) + posisi hadits ini di alur dalil bab (*fiqh tarajim* Ibnu Hajar). Profil sahabat/ulama cukup lewat `<b class="tkh" data-t="...">` |
| `ex` | Penjelasan & Istinbath | `<h4>1. …</h4>` bernomor: makna global, bedah lafaz & *wajhud-dilalah* / kaidah ushul fiqh, kutipan `<figure class="dalil">` terverifikasi |
| `hk` | Peta Pendapat Madzhab | Netral-deskriptif: tabel 4 kolom `.tbl.hk` (wajib untuk Tier A, dianjurkan untuk B bila ada khilaf, ringkas 1 paragraf untuk C/hadits yang disepakati) + ringkasan titik temu & sebab khilaf |
| `is` | Fawaid & Fikih Praktis | Fawaid hukum + `.cards`/`.kasus` penerapan nyata/kontemporer bagi santri & masyarakat |
| `nt` | Miskonsepsi | `<section class="nb nb-k">` berisi `.kr` (Keliru / Yang benar) |

### `syarah/NNN/bab.json`
Memuat `bn`, `id` (judul Indonesia bab), `intro` (pengantar + `<div class="peta">` alur dalil antar-hadits dalam bab), `pohon` *(opsional — SVG peta klasifikasi fikih bab bila memang visual)*, `ks` (`<ol class="ksl">` khulashah fiqhiyyah bab).

## 5. Klasifikasi Tier A / B / C (Terkunci di `tier.json`)

| Tier | Kriteria Objektif | Ambang `cek_mutu.py` |
|---|---|---|
| **A** (~14%) | Hadits pilar bab / kaidah fikih induk (*ummahat al-ahkam*), khilaf besar 4 madzhab, atau matan panjang memuat banyak hukum | `st` ≥ 220, `mf` ≥ 4, `sb` ≥ 200, `ex` ≥ 2.400 (≥ 4 `<h4>`), `hk` ≥ 800 + **tabel `.tbl.hk` ≥ 4 baris**, ≥ 2 `figure.dalil`, `is` ≥ 450 (`.kasus`/`.cards`), `nt` wajib |
| **B** (~38%) | Hadits hukum standar yang berdiri sendiri (1–2 hukum spesifik, khilaf sedang atau disepakati) | `st` ≥ 160, `mf` ≥ 3, `sb` ≥ 140, `ex` ≥ 1.200 (≥ 2 `<h4>`), `hk` ≥ 350, ≥ 1 `figure.dalil`, `is` ≥ 280, `nt` opsional |
| **C** (~48%) | Riwayat cabang/penguat (*mutaba'ah*, diawali *"wa lil-Baihaqi..."*, *"wa fi riwayah..."*), hadits dha'if pembanding, atau hadits singkat berhukum tunggal | `st` ≥ 100, `mf` ≥ 1, `ex` ≥ 450 (≥ 1 `<h4>`, fokus pada tambahan lafaz/illat + rujuk hadits induk), `hk` ≥ 140, `is` ≥ 140, `sb`/`nt`/`dalil` opsional |

## 6. Rujukan & Aturan Nukilan

- **Boleh dikutip berbahasa Arab (`<figure class="dalil">`)** — **hanya** dari tiga kitab di `sumber/`, disalin dari `cari.py … --baris` dan lolos `cari.py cek`:
  - `Subul as-Salam, j/h` — *Subul as-Salam*, Muhammad bin Isma'il ash-Shan'ani (w. 1182 H), 4 jilid (`sumber/subul.txt`).
  - `al-Badr at-Tamam, j/h` — *al-Badr at-Tamam*, al-Qadhi al-Husain al-Maghribi (w. 1119 H), 10 jilid (`sumber/badr.txt`).
  - `at-Talkhish al-Habir, j/h` — *at-Talkhish al-Habir*, Ibnu Hajar al-'Asqalani (w. 852 H), 4 jilid (`sumber/talkhis.txt`).
- **Ayat Al-Qur'an**: selalu salin dari `python3 cari.py ayat s:a` dengan format `<span class="ay" data-r="s:a">﴿…﴾</span>`. Ayat ≥ 5 kata Arab wajib di baris tersendiri `<p class="ayb">…</p>`.
- **Pendamping (parafrase Indonesia dengan atribusi, tanpa kutipan Arab & tanpa nomor halaman)**: *Taudhih al-Ahkam* (al-Bassam), *Minhat al-'Allam* (al-Fauzan), *Fath Dzil Jalal wal Ikram* (Ibnu 'Utsaimin), *Ibanat al-Ahkam* ('Alawi al-Maliki & an-Nuri), *Fath al-Bari*, *Syarh Shahih Muslim* (an-Nawawi), *al-Majmu'* (an-Nawawi), *al-Mughni* (Ibnu Qudamah), *Bidayat al-Mujtahid* (Ibnu Rusyd), *al-Fiqh al-Islami wa Adillatuhu* (az-Zuhaili).
- Teks syarah dari `sumber/` **tidak dimuat utuh** ke HTML pembaca; yang tampil hanya matan *Bulughul Maram*, catatan kaki al-Fahl, dan syarah terstruktur beserta kutipan pilihan `figure.dalil`.

## 7. Aturan Visual & SVG (Proporsional, Tidak Dipaksakan!)

- **SVG bersifat OPSIONAL** — jangan memaksakan setiap hadits memakai SVG. Hadits yang cukup jelas dengan prosa/tabel tidak perlu diberi SVG.
- Gunakan SVG **hanya** bila benar-benar membantu memetakan struktur fikih (mis. pembagian jenis air di `bab.json`, batas waktu 5 shalat, rentang nisab zakat, alur manasik haji, skema ahli waris, silsilah *takhshish*/*naskh* dalil).
- Bila SVG dipakai, wajib memenuhi standar `cek_mutu.py`:
  1. Atribut `data-bentuk` dari KATALOG (`pohon`, `sungai`, `timeline`, `peta`, `spektrum`, `timbangan`, `perisai`, `cermin`, `kosmos`, `lingkaran`, `radial`, `venn`, `tangga`, `piramida`, `gunung`, `jembatan`, `siklus`, `gelombang`, `naskah`, `simpul`, `matriks`, `kartu`, `alur`).
  2. Hanya kelas resmi `sv-*` (`sv-box`, `sv-acc`, `sv-q`, `sv-gold`, `sv-bad`, `sv-t`, `sv-s`, `sv-n`, `sv-ar`, `sv-cn`, `sv-acc-t`, `sv-q-t`, `sv-gold-t`, `sv-bad-t`, `sv-ln`). **Tanpa `#hex`.**
  3. Minimal satu bentuk non-kotak (`circle`/`ellipse`/`path`/`polygon`); bukan kotak monoton (`rect` ≥ 75% ditolak kecuali `matriks`/`kartu`).
  4. Dalam satu bab, bentuk yang sama tidak boleh dipakai berturut-turut.

## 8. Gaya Bahasa & Tokoh

- Bahasa Indonesia baku yang hangat, jernih, mengalir seperti guru madrasah/pesantren yang menerangkan fikih dengan tertib.
- **Dilarang jargon akademis Barat** (*epistemologis, ontologis, eksistensial, pedagogis, retoris, dialektis, hermeneutik, diskursus, paradigma, konstruksi sosial*, dll.).
- **Dilarang kata internal** (`unit ini`, `halaman ini`, `kode h123`); sebut **"hadits ini"**, **"bahasan ini"**, atau **"hadits no. 5"**.
- Ejaan baku: **Al-Qur'an**, **taubat**, *radhiyallahu 'anhu/'anha/'anhuma*, ﷺ untuk Nabi.
- Transliterasi miring `<em>`: *'ain* = ', *hamzah* = ', *al-* bersambung (*ash-Shan'ani*, *al-'Asqalani*), tanpa titik/garis diakritik. Nama lazim pakai ejaan Indonesia (Abu Hurairah, Aisyah, Umar, Utsman, Imam Syafi'i, Imam Malik, Imam Abu Hanifah, Imam Ahmad).
- **Tokoh**: `<b class="tkh" data-t="Kunci">Nama</b>` pada penyebutan pertama di setiap hadits/bab; kunci wajib ada di `syarah/tokoh.json` (atau `syarah/tokoh-tambahan/*.json` saat paralel).

## 9. Eksekusi Satu Jilid dengan Banyak Agen

Cakupan 4 jilid ada di `jilid.json`:
- **Jilid 1**: Muqaddimah + Kitab Thaharah + Kitab Shalat (Bab 0–27, 532 hadits)
- **Jilid 2**: Kitab Jenazah, Zakat, Puasa, Haji (Bab 28–41, 247 hadits)
- **Jilid 3**: Kitab Jual Beli, Nikah, Talak (Bab 42–78, 377 hadits)
- **Jilid 4**: Kitab Jinayat, Hudud, Jihad, Makanan, Sumpah, Peradilan, Pembebasan Budak, al-Jami' (Bab 79–107, 412 hadits)

Alur orkestrasi:
1. Orkestrator baca `PANDUAN.md`, `AGENTS.md`, `PROGRES.md`, dan acuan emas (`syarah/001/bab.json`, `syarah/001/h1.json` [A], `syarah/001/h11.json` [B], `syarah/001/h4.json` [C]).
2. **Tahap A**: satu sub-agen per bab menulis `syarah/NNN/bab.json` (lulus `cek_mutu.py N`); untuk Jilid 1, kerjakan juga Muqaddimah Ibnu Hajar (`syarah/000/m0.json`, lulus `cek_mutu.py m0`).
3. **Tahap B**: hadits dalam satu bab dibagi ke paket 4–6 hadits berurutan; sub-agen hanya menyentuh berkas hadits paketnya + `syarah/tokoh-tambahan/NNN-PAKET.json`.
4. **Tahap C (orkestrator)**: `python3 gabung_tokoh.py` → `python3 cek_mutu.py N --lengkap` = 0 → `python3 build.py N` → audit acak minimal 5 hadits → perbarui `PROGRES.md` → commit & push.
