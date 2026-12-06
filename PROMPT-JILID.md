Kerjakan **Jilid X** *Bulughul Maram* sampai tuntas secara paralel dengan banyak sub-agen sesuai `PANDUAN.md` §9 dan `AGENTS.md`.

Aturan singkat:
1. Baca `PANDUAN.md`, `AGENTS.md`, `PROGRES.md`, `jilid.json`, dan acuan emas (`syarah/001/bab.json`, `syarah/001/h1.json` [A], `syarah/001/h11.json` [B], `syarah/001/h4.json` [C]).
2. Cek bab & hadits yang belum selesai di jilid ini lewat `python3 ambil.py --daftar`. Yang sudah ada & lulus tidak ditulis ulang.
3. Kerjakan **gelombang demi gelombang** (mis. 2–4 bab paralel per gelombang agar rapi dan terkontrol):
   - **Tahap A**: tiap bab dikerjakan satu sub-agen untuk `syarah/NNN/bab.json` (lulus `python3 cek_mutu.py N`). Khusus Jilid 1, kerjakan juga `syarah/000/m0.json` (Muqaddimah Ibnu Hajar, lulus `python3 cek_mutu.py m0`).
   - **Tahap B**: bagi hadits per bab menjadi paket 4–6 hadits berurutan; tiap sub-agen **hanya** menyentuh berkas hadits paketnya + `syarah/tokoh-tambahan/NNN-PAKET.json` (dilarang menyentuh `tokoh.json`, `PROGRES.md`, atau berkas bab lain). Wajib: harakat Opsi B di `mt` (konsonan & `<sup class="fn">` utuh 100%), kutipan Arab terverifikasi `cari.py cek`, ayat dari `cari.py ayat`, sikap netral-deskriptif 4 madzhab, tier sesuai `tier.json` (dilarang diturunkan), dan **SVG opsional** (pakai hanya jika benar-benar memperjelas konsep fikih).
   - **Tahap C (orkestrator, tiap bab selesai)**: `python3 gabung_tokoh.py` → `python3 cek_mutu.py N --lengkap` (wajib `TOTAL ISSUES: 0`; perbaiki `[BOILERPLATE]` / `[SVG ULANG]` bila ada) → `python3 build.py N` → audit acak sampel hadits → perbarui `PROGRES.md` → `git add -A && git commit && git push` per bab (atau per gelombang) agar progres selalu aman di GitHub.
4. Di akhir Jilid X, pastikan seluruh bab dalam jilid lulus `cek_mutu.py N --lengkap`, `python3 build.py` berjalan bersih tanpa GALAT (ukuran HTML < 10 MB), dan seluruh hasil sudah di-push ke `main`.
