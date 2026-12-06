# Sumber Teks Proyek *Bulughul Maram*

Semua berkas di folder ini adalah sumber kerja dan rujukan verifikasi (tidak dimuat utuh ke HTML pembaca). Kutipan berbahasa Arab (`<figure class="dalil">`) di syarah **hanya** boleh diambil dari tiga kitab syarah/takhrij di bawah ini lewat `cari.py`, dan ayat Al-Qur'an lewat `cari.py ayat`.

| Berkas | Kitab & Edisi | Asal OpenITI / Sumber | Fungsi |
|---|---|---|---|
| `subul.txt` | *Subul as-Salam Syarh Bulugh al-Maram*, Muhammad bin Isma'il ash-Shan'ani (w. 1182 H), 4 jilid | `OpenITI/1200AH` (`1182IbnIsmacilSancani.SubulSalam.ShamAY0034278-ara1`) | Syarah induk domain publik untuk pencarian & kutipan Arab (`cari.py subul`, `ambil.py hN --subul`) |
| `badr.txt` | *al-Badr at-Tamam Syarh Bulugh al-Maram*, al-Qadhi al-Husain bin Muhammad al-Maghribi (w. 1119 H), 10 jilid | `OpenITI/1125AH` (`1119IbnMuhammadMaghribi.BadrTamam.Sham19Y0017747-ara1`) | Syarah induk domain publik yang diringkas *Subulus Salam*; kaya rincian khilaf 4 madzhab (`cari.py badr`) |
| `talkhis.txt` | *at-Talkhish al-Habir fi Takhrij Ahadits ar-Rafi'i al-Kabir*, Ibnu Hajar al-'Asqalani (w. 852 H), 4 jilid | `OpenITI/0875AH` (`0852IbnHajarCasqalani.TalkhisHabir.ShamAY0034124-ara1`) | Takhrij hadits fikih Syafi'iyah domain publik karya Ibnu Hajar sendiri (`cari.py talkhis`) |
| `quran.json` | Teks Al-Qur'an rasm Utsmani + terjemah Kemenag | Salinan dari seri Maktabah (`udox14/milal`) | Sumber resmi `<span class="ay" data-r="s:a">` via `cari.py ayat` |
| `subul-index.json` | Peta otomatis `h1..h1568` → baris & halaman di `subul.txt` | Hasil `sumber/index_subul.py` | Dipakai `ambil.py hN --subul` |
| `index_subul.py` | Pembangun `subul-index.json` & draf awal `tier.json` | Skrip proyek | Pemetaan otomatis hadits → *Subulus Salam* |

> **Catatan Hak Cipta:** Berkas mentah `bulugh-alfahl.txt` beserta seluruh 2.049 catatan kaki berbahasa Arab karya Dr. Mahir Yasin al-Fahl telah dihapus dari repositori dan dari `data.json`/`dist/*.html`. Seluruh matan *Bulughul Maram* karya Ibnu Hajar (w. 852 H) serta kutipan *Subul as-Salam*, *al-Badr at-Tamam*, dan *at-Talkhish al-Habir* merupakan karya klasik domain publik.
