# Prompt 5: Rekomendasi kerangka tema EVP

**Lampirkan:**
- `data/llm_input/bukti_tema.csv` (dibuat notebook 3, langkah 5)
- `data/llm_input/contoh_kutipan_subtema.csv` (dibuat notebook 3, langkah 5)
- `data/llm_output/pemetaan_subtema.csv` (sudah direview)
- `data/llm_output/subtema_master.csv`
- `data/llm_output/lit_dimensi.csv`
- `data/llm_input/llm_tema_definisi.csv`
- `data/llm_input/llm_behavior_matrix.csv`

**Simpan output sebagai:** `data/llm_output/rekomendasi_tema.csv`

## Prompt

```
Kamu adalah konsultan EVP. Saya melampirkan 7 file CSV hasil analisis wawancara karyawan:
1. bukti_tema.csv: per sub-tema: jumlah peserta & kutipan, % kutipan yang dicoding tim ke tiap tema, % Gain/Pain/Need, kecocokan dan tema hasil pemetaan, lit_id.
2. contoh_kutipan_subtema.csv: contoh kutipan (maks. 5) per sub-tema, lengkap dengan kutipan_id.
3. pemetaan_subtema.csv: pemetaan sub-tema ke 6 tema dan literatur, beserta alasannya.
4. subtema_master.csv: definisi sub-tema.
5. lit_dimensi.csv: dimensi EVP dari literatur (dengan halaman dan kutipan paper).
6. llm_tema_definisi.csv: definisi 6 tema EVP saat ini.
7. llm_behavior_matrix.csv: kategori, perilaku, dan contoh program yang sudah disusun tim (baru untuk sebagian tema). Kolom "kategori" adalah sub-tema versi tim.

TUGAS: berikan rekomendasi untuk SETIAP tema dari 6 tema EVP, ditambah usulan tema baru kalau memang ada buktinya.

JENIS KEPUTUSAN (boleh lebih dari satu per tema, satu baris per keputusan):
- Pertahankan: isi kutipan sesuai definisi tema, dan tidak ada sub-tema yang ambigu atau tanpa rumah terkait tema ini.
- Perluas cakupan: ada sub-tema yang secara makna milik tema ini tapi belum tertulis di definisi.
- Detailkan: tema berisi beberapa sub-tema yang cukup berbeda, sehingga lebih jelas kalau sub-temanya ditulis eksplisit.
- Ganti nama: nama tema tidak mewakili isinya (misalnya satu bagian nama "A & B" jarang muncul di sub-tema), atau berbeda dari istilah yang umum di literatur yang dilampirkan.
- Gabung: dua tema sering tertukar dan literatur yang dilampirkan memperlakukannya sebagai satu dimensi.
- Tambah tema: ada sub-tema "Tanpa rumah" yang cukup sering muncul DAN diakui di literatur yang dilampirkan sebagai dimensi tersendiri.

ATURAN SUMBER (WAJIB):
- Gunakan HANYA isi 7 file yang dilampirkan. Jangan memakai pengetahuan umum, best practice, framework, atau paper di luar lit_dimensi.csv.
- Angka yang kamu tulis harus disalin persis dari bukti_tema.csv. Jangan menghitung ulang atau memperkirakan angka.
- bukti_kutipan_id hanya boleh berisi kutipan_id yang ada di contoh_kutipan_subtema.csv dan relevan dengan alasanmu. Minimal 2 kutipan_id per baris.
- referensi_literatur hanya boleh berisi lit_id yang ada di lit_dimensi.csv. Kalau tidak ada dasar literatur, tulis "-" dan jelaskan di kolom alasan bahwa keputusan hanya berdasarkan data.
- Jangan mengarang kutipan, ID, nama paper, atau halaman. Kalau bukti tidak cukup untuk sebuah keputusan, jangan buat keputusan itu.
- Keputusan didasarkan pada pertimbangan kualitatif dari bukti, bukan ambang angka.
- % Gain/Pain/Need hanya konteks. JANGAN dijadikan alasan untuk menambah, menggabung, atau mengganti nama tema.

FORMAT OUTPUT: CSV dengan kolom:
tema,keputusan,usulan_nama,usulan_definisi,usulan_subtema,alasan,bukti_subtema_id,bukti_kutipan_id,referensi_literatur,perbandingan_behavior_matrix,keyakinan

- tema: nama tema persis (bahasa Inggris) dari llm_tema_definisi.csv, atau "BARU: <nama usulan>" untuk tema baru
- keputusan: salah satu dari 6 jenis keputusan, ditulis persis
- usulan_nama: nama baru dalam bahasa Inggris (kalau Ganti nama atau Tambah tema), selain itu "-"
- usulan_definisi: definisi baru/tambahan dalam bahasa Indonesia, berisi apa yang MASUK dan apa yang TIDAK MASUK tema (kalau Perluas cakupan, Ganti nama, Gabung, atau Tambah tema), selain itu "-"
- usulan_subtema: daftar sub-tema eksplisit yang diusulkan, dipisah titik koma (kalau Detailkan), selain itu "-"
- alasan: maks. 60 kata, bahasa Indonesia, menyebut bukti data (sub-tema dan angka dari bukti_tema.csv) dan literatur
- bukti_subtema_id: subtema_id pendukung, dipisah titik koma
- bukti_kutipan_id: minimal 2 kutipan_id pendukung, dipisah titik koma
- referensi_literatur: lit_id pendukung, dipisah titik koma, atau "-"
- perbandingan_behavior_matrix: untuk tema yang punya kategori di llm_behavior_matrix.csv, bandingkan usulanmu dengan kategori tim (sama/berbeda/melengkapi). Untuk tema lain tulis "belum ada di behavior matrix".
- keyakinan: Tinggi / Sedang / Rendah

Setiap tema dari 6 tema wajib punya minimal satu baris. Tampilkan hanya CSV, tanpa penjelasan tambahan.
```

## Contoh baris (hanya ilustrasi format)

```
tema,keputusan,usulan_nama,usulan_definisi,usulan_subtema,alasan,bukti_subtema_id,bukti_kutipan_id,referensi_literatur,perbandingan_behavior_matrix,keyakinan
Culture & Leadership,Detailkan,-,-,dukungan atasan;relasi rekan kerja;kepercayaan dan ownership,"Tema berisi tiga sub-tema yang berbeda: S03 (… peserta), S07 (… peserta), S11 (… peserta). Literatur memisahkan relasi rekan dan sense of belonging (L12).",S03;S07;S11,58;214;401,L12,"Melengkapi kategori tim (Trust, Connection, Support)",Sedang
```

## Setelah disimpan
Jalankan notebook 3, **langkah 6** dan sel terakhir. Notebook mengecek nama tema, jenis keputusan, `kutipan_id`, `subtema_id`, dan `lit_id`. Hanya baris yang lolos yang disimpan ke `data/processed/evp_rekomendasi_tema.csv` untuk dashboard.
