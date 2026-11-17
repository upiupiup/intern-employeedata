# Rencana Evaluasi Kerangka Tema EVP

**Status:** rencana, belum dijalankan
**Data:** `data/processed/evp_clean.csv` (hasil QC: 48 peserta, 712 kutipan, 1.121 coding) dan `data/raw/EVP_Interview_qc.xlsx` (sheet Summary dan Legend Coding)

## Pertanyaan yang ingin dijawab

Apakah 6 tema EVP (Stability & Heritage, Growth & Learning, Culture & Leadership, Reward & Fairness, Innovation & Process, Wellbeing & Flexibility) sudah cukup menggambarkan apa yang disampaikan peserta? Pertanyaan ini dipecah jadi tiga:

| | Pertanyaan | Cara menguji | Alat |
|---|---|---|---|
| **A** | **Cakupan:** ada hal yang disampaikan peserta tapi belum masuk tema mana pun? | Kelompokkan ulang 712 kutipan **tanpa melihat 6 tema** (open coding), lalu cocokkan hasilnya ke 6 tema. Kelompok yang tidak cocok ke mana pun berarti **celah** | LLM (dibatasi hanya ke kutipan, wajib menyebut `kutipan_id`) + dicek manual |
| **B** | **Tumpang tindih:** ada tema yang batasnya kabur? | Hitung pasangan tema yang sering muncul dalam satu kutipan, baca contohnya, dan cek apakah definisi di Legend saling beririsan | Python (pasti dan bisa diulang) |
| **C** | **Kejelasan untuk orang luar:** apakah orang baru bisa memakai definisinya dengan konsisten? | **Uji pembaca eksternal:** LLM hanya diberi nama + definisi tema dari Legend, lalu mengkodekan ulang kutipan. Hasilnya dibandingkan dengan coding tim (confusion matrix). Tema yang sering tertukar berarti definisinya kurang jelas | LLM + Python |

## Bukti awal (sudah dicek)

1. **41% kutipan (290 dari 712) dicoding ke lebih dari 1 tema.** Pasangan yang paling sering muncul bersama:

   | Pasangan tema | Kutipan |
   |---|---|
   | Culture + Growth | 98 |
   | Growth + Reward | 55 |
   | Culture + Reward | 55 |
   | Culture + Innovation | 48 |
   | Growth + Innovation | 48 |
   | Growth + Wellbeing | 32 |

2. **Pewarnaan kata kunci oleh tim sangat konsisten.** Hanya 3 dari 305 kata kunci yang diwarnai ke lebih dari 1 tema (karir, improvement, branding). Artinya tim sendiri sudah konsisten, jadi kalau ada masalah, kemungkinan besar ada di **definisi tertulisnya**, bukan di coder. Karena itu uji C penting.
3. **Definisi di Legend sudah beririsan:**
   - "promosi" masuk cakupan Reward, padahal "career growth" ada di Growth;
   - "apresiasi" masuk Reward, padahal dekat dengan "atasan supportif" di Culture;
   - 4 nama tema menggabungkan dua konsep (Stability **&** Heritage, Reward **&** Fairness, Innovation **&** Process, Wellbeing **&** Flexibility);
   - Point dan Resiko di Legend baru terisi untuk 3 dari 6 tema.
4. **Risiko di Legend tidak muncul di tema yang seharusnya.** Risiko "Too traditional" milik Stability ternyata lebih banyak muncul sebagai keluhan **Innovation** (konservatif, lambat, manual).

## Aturan pemakaian LLM

- Input hanya teks kutipan + `kutipan_id`. Nama dan demografi peserta **tidak dikirim**.
- Setiap poin hasil LLM wajib menyebut `kutipan_id` pendukung. ID dicek oleh kode, dan poin dengan ID yang tidak valid dibuang.
- **Jumlah peserta dihitung oleh Python** dari ID, bukan oleh LLM.
- Poin yang didukung kurang dari 2 peserta tidak dilaporkan.
- Hasil disimpan ke file dan **dibaca tim sebelum dipakai**, tidak dibuat ulang setiap kali notebook dijalankan.

## Bentuk hasil

**Utama: dokumen "Evaluasi Kerangka Tema EVP" (2–3 halaman)**
1. Jawaban singkat untuk A, B, dan C
2. Bukti: angka + 2–3 contoh kutipan per temuan
3. Rekomendasi konkret:
   - definisi baru per tema dengan aturan *masuk / tidak masuk* dan contoh;
   - batas yang jelas untuk pasangan yang kabur, misalnya "promosi → Growth, kecuali soal kenaikan gaji → Reward";
   - tema atau sub-tema baru kalau ditemukan celah.

**Pendukung di dashboard (opsional, 1 bagian kecil)**
- Heatmap **tema yang sering tertukar** (hasil uji C)
- Tabel **sub-tema per tema** beserta jumlah peserta

## Langkah kerja

| # | Langkah | Butuh LLM? | Status |
|---|---|---|---|
| 1 | Analisis tumpang tindih (B): co-occurrence, contoh kutipan per pasangan, review definisi Legend | Tidak | Bisa dimulai |
| 2 | Siapkan notebook untuk A dan C: pengelompokan kutipan, format prompt, validasi ID, hitung peserta | Tidak | Bisa dimulai |
| 3 | Jalankan open coding (A) | Ya | Menunggu izin |
| 4 | Jalankan uji pembaca eksternal (C) + confusion matrix | Ya | Menunggu izin |
| 5 | Review hasil bersama tim | Tidak | Setelah 3–4 |
| 6 | Tulis dokumen evaluasi + (opsional) bagian di dashboard | Tidak | Setelah 5 |

## Yang perlu dipastikan dulu

1. **Izin memakai LLM untuk data wawancara**, dan tool mana yang boleh dipakai (ditanyakan ke manager bersama soal anonimitas).
2. **Siapa yang meminta dan keputusan apa yang akan diambil.** Apakah tema akan direvisi sebelum EVP difinalkan, atau hanya catatan.
3. **Sumber definisi tema.** Hanya sheet Legend Coding, atau ada dokumen definisi lain dari tim.
