# Prompt 3: Satukan sub-topik menjadi sub-tema

**Lampirkan:** `data/llm_input/subtopik_frekuensi.csv` (dibuat notebook 3, langkah 2)
**Simpan output sebagai:** `data/llm_output/subtema_master.csv`

## Prompt

```
Kamu adalah analis riset kualitatif. Saya melampirkan file CSV berisi daftar sub-topik hasil open coding wawancara karyawan. Kolomnya: subtopik, kutipan (jumlah kutipan), peserta (jumlah peserta), contoh_kutipan_id, contoh_kutipan (contoh teks, sudah disamarkan).

TUGAS: satukan sub-topik yang maknanya sama atau sangat dekat menjadi SUB-TEMA.

ATURAN SUMBER (WAJIB):
- Gunakan HANYA isi file yang dilampirkan. Jangan menambah topik yang tidak ada di file, dan jangan memakai kerangka/framework dari luar.
- Definisi sub-tema harus didasarkan pada sub-topik anggotanya dan contoh kutipan di file.
- Jangan mengubah teks sub-topik. Salin persis seperti di file saat menulis anggota.

ATURAN SUB-TEMA:
- Target sekitar 20–35 sub-tema.
- Setiap sub-topik masuk TEPAT SATU sub-tema (tidak boleh ganda, tidak boleh terlewat).
- Sub-tema sebaiknya didukung minimal 2 peserta (jumlahkan kolom peserta anggotanya sebagai perkiraan). Kalau kurang, gabungkan ke sub-tema terdekat. Kalau tidak ada yang dekat, masukkan ke sub-tema "S99 lainnya".
- Sub-topik "tidak ada topik" dimasukkan ke "S99 lainnya".
- Nama sub-tema: bahasa Indonesia, 2–5 kata, menjelaskan APA yang dibicarakan (bukan penilaian positif/negatif).
- JANGAN memakai nama tema berikut sebagai nama sub-tema: stability, heritage, growth, learning, culture, leadership, reward, fairness, innovation, process, wellbeing, flexibility.
- Jangan menggabungkan topik yang berbeda hanya supaya jumlah sub-tema sedikit. Kalau dua topik berbeda makna (misalnya "beban kerja" dan "fleksibilitas jam kerja"), pisahkan.

FORMAT OUTPUT: CSV dengan kolom:
subtema_id,subtema,definisi,anggota_subtopik

- subtema_id: S01, S02, ... (S99 untuk "lainnya")
- definisi: 1–2 kalimat bahasa Indonesia tentang cakupan sub-tema, berdasarkan anggotanya
- anggota_subtopik: semua sub-topik anggota, disalin persis, dipisah titik koma (;)

Tampilkan hanya CSV, tanpa penjelasan tambahan.
```

## Contoh baris (hanya ilustrasi format)

```
subtema_id,subtema,definisi,anggota_subtopik
S01,isi dan tantangan pekerjaan,"Hal yang dibicarakan tentang pekerjaan itu sendiri: jenis tugas, tantangan, dan kesesuaian dengan minat.",tantangan pekerjaan;kesesuaian jobdesk;variasi tugas
```

## Setelah disimpan
1. Jalankan notebook 3, **langkah 3**. Notebook mengecek tidak ada sub-topik yang ganda atau terlewat, lalu menampilkan jumlah kutipan dan peserta per sub-tema.
2. **✋ Review 1:** baca nama dan definisi sub-tema. Apakah masuk akal? Ada yang terlalu luas, atau terlalu sempit? Kalau perlu, edit `subtema_master.csv` (catat perubahannya di kolom `catatan_review`) atau jalankan ulang prompt dengan catatan perbaikan.
