# Sumber Teks Proyek *Bulughul Maram*

Semua berkas di folder ini adalah sumber kerja dan rujukan verifikasi (tidak dimuat utuh ke HTML pembaca). Kutipan berbahasa Arab (`<figure class="dalil">`) di syarah **hanya** boleh diambil dari tiga kitab syarah/takhrij di bawah ini lewat `cari.py`, dan ayat Al-Qur'an lewat `cari.py ayat`.

| Berkas | Kitab & Edisi | Asal OpenITI / Sumber | Fungsi |
|---|---|---|---|
| `bulugh-alfahl.txt` | *Bulugh al-Maram min Adillat al-Ahkam*, Ibnu Hajar al-'Asqalani (w. 852 H), tahqiq Dr. Mahir Yasin al-Fahl (Dar al-Qabas, Riyadh 1435 H) | `OpenITI/0875AH` (`0852IbnHajarCasqalani.BulughMaram.Sham19Y0017757-ara3`) | Matan utama (17 kitab, 108 bab, 1.568 hadits) + 2.117 catatan takhrij al-Fahl |
| `subul.txt` | *Subul as-Salam Syarh Bulugh al-Maram*, Muhammad bin Isma'il ash-Shan'ani (w. 1182 H), 4 jilid | `OpenITI/1200AH` (`1182IbnIsmacilSancani.SubulSalam.ShamAY0034278-ara1`) | Syarah induk untuk pencarian & kutipan Arab (`cari.py subul`, `ambil.py hN --subul`) |
| `badr.txt` | *al-Badr at-Tamam Syarh Bulugh al-Maram*, al-Qadhi al-Husain bin Muhammad al-Maghribi (w. 1119 H), 10 jilid | `OpenITI/1125AH` (`1119IbnMuhammadMaghribi.BadrTamam.Sham19Y0017747-ara1`) | Syarah induk yang diringkas *Subulus Salam*; kaya rincian khilaf 4 madzhab (`cari.py badr`) |
| `talkhis.txt` | *at-Talkhish al-Habir fi Takhrij Ahadits ar-Rafi'i al-Kabir*, Ibnu Hajar al-'Asqalani (w. 852 H), 4 jilid | `OpenITI/0875AH` (`0852IbnHajarCasqalani.TalkhisHabir.ShamAY0034124-ara1`) | Takhrij hadits fikih Syafi'iyah karya Ibnu Hajar sendiri (`cari.py talkhis`) |
| `quran.json` | Teks Al-Qur'an rasm Utsmani + terjemah Kemenag | Salinan dari seri Maktabah (`udox14/milal`) | Sumber resmi `<span class="ay" data-r="s:a">` via `cari.py ayat` |
| `koreksi.json` | Daftar koreksi salah ketik nyata pada `bulugh-alfahl.txt` | Dikelola proyek | Diterapkan oleh `sumber/parse.py` |
| `subul-index.json` | Peta otomatis `h1..h1568` → baris & halaman di `subul.txt` | Hasil `sumber/index_subul.py` | Dipakai `ambil.py hN --subul` |
| `parse.py` | Pengurai `bulugh-alfahl.txt` → `data.json` | Skrip proyek | Menjaga keselarasan nomor hadits & catatan kaki |
| `index_subul.py` | Pembangun `subul-index.json` & draf awal `tier.json` | Skrip proyek | Pemetaan otomatis hadits → *Subulus Salam* |
