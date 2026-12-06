Kerjakan **Jilid X** *Bulughul Maram* secara paralel dengan banyak sub-agen sesuai `PANDUAN.md` §9 dan `AGENTS.md`.

Aturan singkat:
1. Baca `PANDUAN.md`, `AGENTS.md`, `PROGRES.md`, `jilid.json`, dan acuan emas (`syarah/001/bab.json`, `syarah/001/h1.json`, `syarah/001/h3.json`, `syarah/001/h5.json`).
2. Cek bab yang belum selesai di jilid ini lewat `python3 ambil.py --daftar`. Yang sudah lulus tidak ditulis ulang.
3. Tahap A: tiap bab dikerjakan satu sub-agen untuk `syarah/NNN/bab.json` (lulus `python3 cek_mutu.py N`).
4. Tahap B: bagi hadits per bab menjadi paket 4–6 hadits berurutan; tiap sub-agen hanya menyentuh berkas hadits paketnya + `syarah/tokoh-tambahan/NNN-PAKET.json`. Wajib harakat Opsi B di `mt`, kutipan Arab terverifikasi `cari.py`, sikap netral-deskriptif 4 madzhab, dan tidak memaksakan SVG bila tidak perlu.
5. Tahap C (orkestrator): `python3 gabung_tokoh.py` → `python3 cek_mutu.py N --lengkap` = 0 → `python3 build.py N` → audit acak minimal 5 hadits → perbarui `PROGRES.md` → commit per bab & push.
