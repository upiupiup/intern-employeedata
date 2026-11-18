# Prompt 2: Open coding sub-topik per kutipan

**Lampirkan:** `data/llm_input/llm_kutipan_batch1.csv` (lalu batch2, batch3, batch4 secara bergantian)
**Simpan output sebagai:** `data/llm_output/subtopik_kutipan_batch1.csv` (dan seterusnya sesuai nomor batch)

Jalankan 4 kali, satu batch per giliran. Untuk batch 2–4, tempelkan juga **daftar sub-topik yang sudah dipakai di batch sebelumnya** (bagian "Daftar label sebelumnya" di bawah prompt), supaya label yang sama dipakai ulang dan tidak muncul banyak variasi.

## Prompt

```
Kamu adalah analis riset kualitatif. Saya melampirkan file CSV berisi kutipan hasil wawancara karyawan tentang pengalaman bekerja di sebuah perusahaan. Kolomnya: kutipan_id, kelompok_pertanyaan (pertanyaan wawancara yang dijawab), kutipan (jawaban, sudah disamarkan; [NAMA] = nama orang yang disamarkan).

TUGAS: open coding. Untuk SETIAP kutipan, tentukan 1–3 sub-topik yang dibicarakan.

ATURAN SUMBER (WAJIB):
- Gunakan HANYA isi file yang dilampirkan. Jangan menambah informasi, asumsi, atau konteks dari luar file.
- Sub-topik harus benar-benar ada di teks kutipan tersebut. Jangan menebak maksud yang tidak tertulis.
- Jangan mengarang kutipan_id. Pakai kutipan_id persis seperti di file.
- Kalau kutipan tidak membicarakan topik apa pun yang bermakna (misalnya hanya "-"), tulis subtopik "tidak ada topik".

ATURAN SUB-TOPIK:
- Sub-topik = APA yang dibicarakan, bukan penilaian positif/negatif. Contoh benar: "kejelasan jenjang karier", "beban kerja", "dukungan atasan". Contoh salah: "karier bagus", "atasan kurang support".
- Frasa benda bahasa Indonesia, 2–5 kata, huruf kecil.
- JANGAN memakai nama tema berikut sebagai label (supaya pengelompokan tidak terpengaruh kerangka yang ada): stability, heritage, growth, learning, culture, leadership, reward, fairness, innovation, process, wellbeing, flexibility.
- Pakai label yang sama untuk topik yang sama di seluruh batch (lihat daftar label sebelumnya kalau ada). Buat label baru hanya kalau topiknya memang berbeda.
- Gunakan kelompok_pertanyaan hanya sebagai konteks untuk memahami jawaban. Jangan menjadikan pertanyaannya sebagai sub-topik.

FORMAT OUTPUT: CSV dengan kolom:
kutipan_id,subtopik,alasan_singkat

- Satu baris per pasangan kutipan–sub-topik (kutipan dengan 3 sub-topik = 3 baris).
- alasan_singkat: maks. 15 kata, menyebut kata/frasa di kutipan yang menjadi dasar sub-topik.
- SEMUA kutipan_id di file harus muncul minimal satu kali.

Tampilkan hanya CSV, tanpa penjelasan tambahan. Kalau terpotong, saya akan meminta lanjutan.
```

**Daftar label sebelumnya** (isi untuk batch 2–4; ambil kolom `subtopik` unik dari output batch sebelumnya):
```
Label sub-topik yang sudah dipakai di batch sebelumnya (pakai ulang kalau topiknya sama):
<tempel daftar label di sini, satu per baris>
```

## Contoh baris (hanya ilustrasi format)

```
kutipan_id,subtopik,alasan_singkat
2,peluang pengembangan karier,"""karir masih bisa berkembang untuk ke depannya"""
2,gaji dan benefit,"""benefit salary cukup memuaskan"""
```

## Setelah keempat batch disimpan
Jalankan notebook 3, **langkah 2**. Notebook mengecek semua `kutipan_id` valid, tidak ada kutipan yang terlewat, lalu membuat `data/llm_input/subtopik_frekuensi.csv` untuk prompt 3.
