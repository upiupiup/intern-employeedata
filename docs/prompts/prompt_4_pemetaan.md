# Prompt 4: Pemetaan sub-tema ke 6 tema EVP dan ke literatur

**Lampirkan:**
- `data/llm_output/subtema_master.csv` (sudah direview)
- `data/llm_input/llm_tema_definisi.csv`
- `data/llm_output/lit_dimensi.csv` (yang lolos cek di notebook 3, langkah 1)

**Simpan output sebagai:** `data/llm_output/pemetaan_subtema.csv`

## Prompt

```
Kamu adalah analis HR. Saya melampirkan 3 file CSV:
1. subtema_master.csv: daftar sub-tema hasil analisis wawancara karyawan (subtema_id, subtema, definisi, anggota_subtopik).
2. llm_tema_definisi.csv: definisi 6 tema EVP perusahaan saat ini (tema, cakupan, point, resiko). Kolom point dan resiko hanya terisi untuk sebagian tema.
3. lit_dimensi.csv: dimensi EVP dari literatur (lit_id, paper, tahun, framework, dimensi, definisi, contoh_atribut, halaman, kutipan_singkat).

TUGAS: untuk SETIAP sub-tema, tentukan (a) apakah sub-tema itu tertampung di 6 tema EVP saat ini, dan (b) dimensi literatur mana yang paling sesuai.

ATURAN SUMBER (WAJIB):
- Gunakan HANYA isi 3 file yang dilampirkan. Jangan memakai pengetahuan umum, framework, atau paper di luar lit_dimensi.csv.
- Penilaian "tertampung" harus berdasarkan TEKS definisi tema di llm_tema_definisi.csv (kolom cakupan, point, resiko), bukan berdasarkan pendapatmu tentang tema tersebut.
- Rujukan literatur hanya boleh memakai lit_id yang ada di lit_dimensi.csv. Jangan mengarang lit_id.
- Kalau tidak ada dimensi literatur yang sesuai, tulis "-" di kolom lit_id dan jelaskan "tidak ada padanan di literatur yang dilampirkan".

ATURAN KECOCOKAN:
- "Cocok": sub-tema jelas tertampung di SATU tema, karena maknanya tertulis atau tercakup langsung oleh definisi tema itu.
- "Ambigu": sub-tema bisa masuk ke DUA tema atau lebih, karena definisinya beririsan.
- "Tanpa rumah": sub-tema tidak tertampung oleh definisi tema mana pun.
- Nama tema ditulis persis seperti di llm_tema_definisi.csv (bahasa Inggris).

FORMAT OUTPUT: CSV dengan kolom:
subtema_id,kecocokan,tema_utama,tema_alternatif,alasan_tema,lit_id,alasan_literatur,keyakinan

- tema_utama: satu tema yang paling sesuai, atau "-" kalau Tanpa rumah
- tema_alternatif: tema lain yang juga mungkin (pisah titik koma), wajib diisi kalau Ambigu, selain itu "-"
- alasan_tema: maks. 30 kata, wajib menyebut frasa dari definisi tema yang menjadi dasar (atau menjelaskan kenapa tidak ada yang cocok)
- lit_id: satu atau lebih lit_id yang sesuai (pisah titik koma), atau "-"
- alasan_literatur: maks. 30 kata, menyebut dimensi literatur dan kenapa sesuai
- keyakinan: Tinggi / Sedang / Rendah

SEMUA subtema_id di subtema_master.csv harus muncul tepat satu kali. Tampilkan hanya CSV, tanpa penjelasan tambahan.
```

## Contoh baris (hanya ilustrasi format)

```
subtema_id,kecocokan,tema_utama,tema_alternatif,alasan_tema,lit_id,alasan_literatur,keyakinan
S01,Tanpa rumah,-,-,"Tidak ada definisi tema yang menyebut isi atau tantangan pekerjaan itu sendiri",L01,"Sesuai Interest value (Berthon et al.): daya tarik pekerjaan yang menarik dan menantang",Sedang
```

## Setelah disimpan
1. Jalankan notebook 3, **langkah 4** (cek `subtema_id`, nama tema, dan `lit_id` valid).
2. **✋ Review 2:** cek terutama sub-tema berstatus **Ambigu** dan **Tanpa rumah**, karena keduanya paling menentukan rekomendasi. Edit kalau perlu (catat di `catatan_review`).
3. Jalankan notebook 3, **langkah 5**, untuk membuat `bukti_tema.csv` dan `contoh_kutipan_subtema.csv` (input prompt 5).
