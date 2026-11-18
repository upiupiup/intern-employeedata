# Rencana Evaluasi Kerangka Tema EVP

**Status:** rencana, belum dijalankan
**Hasil dipakai di:** halaman **Detail EVP** di dashboard

## Tujuan

Menguji apakah **6 tema EVP** (Stability & Heritage, Growth & Learning, Culture & Leadership, Reward & Fairness, Innovation & Process, Wellbeing & Flexibility) sudah mencakup semua yang dibicarakan peserta wawancara. Pengujian berdasarkan dua sumber:

1. **Data wawancara:** apa saja yang dibicarakan peserta (712 kutipan, 48 peserta, hasil QC).
2. **Literatur EVP:** 8 paper di `data/paper/`.

Hasil akhirnya adalah **keputusan per tema** (lihat bagian Jenis keputusan) beserta usulan tema baru kalau ada. Setiap klaim harus punya **referensi**: ID kutipan untuk klaim berbasis data, dan paper + halaman untuk klaim berbasis literatur.

## Sumber

| Sumber | Isi | Dipakai untuk |
|---|---|---|
| `data/processed/evp_clean.csv` | 712 kutipan, 1.121 coding (`kutipan_id`, `kutipan`, `kelompok_pertanyaan`, `tema`, `tipe`, `segment`) | Kutipan untuk LLM, penghitungan bukti |
| `data/raw/EVP_Interview_qc.xlsx`, sheet **Legend Coding** | Definisi tema (Cakupan, Point, Resiko) | Definisi tema saat ini |
| `data/paper/` | 8 paper EVP / employer branding (lihat tabel di bawah) | Dimensi literatur |
| `data/raw/EVP_Interview_qc.xlsx`, **Sheet1 (EVP Behavior Matrix)** | Terjemahan "Point" per tema menjadi kategori, perilaku perusahaan, dan contoh program. Baru 3 tema (Stability, Growth, Culture) | **Hanya pembanding di langkah 6.** Kolom Kategori = sub-tema versi tim. Tidak dipakai di langkah 2–4 karena isinya rencana tindakan, bukan definisi tema |

| Paper | Framework / dimensi |
|---|---|
| Berthon, Ewing & Hah (2005) | EmpAt: Interest, Social, Economic, Development, Application value |
| Caputo et al. (2023) | EmpAt versi Italia + skala reputasi |
| Ružić et al. (2023) | 6 dimensi employer attractiveness untuk Gen Z |
| Bronlet et al. | Faktor ekstrinsik (salary, benefits, career) dan intrinsik (work environment, work purpose, job strain) |
| Lo et al. | Economic / Functional / Psychological EVP + atribut rinci dari job posting |
| Kilson et al. | Employer positioning online, social diversity |
| Kristia et al. | EVP untuk Gen Y/Z di perusahaan sustainable (karier, WLB, suasana supportif, etika, D&I) |
| Adinda et al. | 4 pilar EVP Telkom: Learn, Grow, Contribute to Indonesia, Great Place to Elevate Global Leaders |

## Hipotesis awal (akan diuji, bukan kesimpulan)

Dari cek kata kunci di data dan sekilas literatur:

- **Isi pekerjaan / tantangan** (sekitar 19 peserta) dan **purpose / kontribusi / kebanggaan** (sekitar 28 peserta) dibicarakan peserta tapi dicoding **tersebar ke banyak tema**. Di literatur, keduanya muncul sebagai dimensi tersendiri (Interest value, Application value, work purpose, Contribute to Indonesia).
- **41% kutipan** dicoding ke lebih dari 1 tema. Pasangan yang paling sering: Culture + Growth (98 kutipan), Growth + Reward (55), Culture + Reward (55).
- Definisi di Legend beririsan: "promosi" ada di Reward padahal "career growth" ada di Growth, dan "apresiasi" ada di Reward padahal dekat dengan "atasan supportif" di Culture.
- Risiko "Too traditional" milik Stability lebih banyak muncul sebagai keluhan Innovation.
- Pewarnaan kata kunci oleh tim konsisten (hanya 3 dari 305 kata kunci diwarnai ke lebih dari 1 tema). Jadi kalau ada masalah, kemungkinan besar ada di **definisi**, bukan di coder.

## Jenis keputusan

Keputusan diambil secara **kualitatif dengan bukti** (tanpa ambang angka). Satu tema boleh mendapat lebih dari satu keputusan.

| Keputusan | Definisi |
|---|---|
| **Pertahankan** | Isi kutipan sesuai definisi tema, dan tidak ada sub-tema yang ambigu atau tanpa rumah terkait tema ini |
| **Perluas cakupan** | Ada sub-tema yang secara makna milik tema ini tapi belum tertulis di definisi Legend |
| **Detailkan** | Tema berisi beberapa sub-tema yang cukup berbeda, sehingga lebih jelas kalau sub-temanya ditulis eksplisit |
| **Ganti nama** | Nama tema tidak mewakili isinya (misalnya satu bagian nama "A & B" jarang muncul), atau berbeda dari istilah yang umum di literatur |
| **Gabung** | Dua tema sering tertukar dan literatur memperlakukannya sebagai satu dimensi |
| **Tambah tema** | Ada sub-tema tanpa rumah yang cukup sering muncul **dan** diakui di literatur sebagai dimensi tersendiri |

**Gain / Pain / Need tidak dipakai untuk keputusan kerangka tema.** Sebuah topik tetap butuh "rumah" entah dibicarakan positif atau negatif. Sebaran Gain/Pain/Need per sub-tema hanya ditampilkan sebagai konteks di dashboard.

## Aturan umum

- **Prompt berbahasa Indonesia, nama tema tetap bahasa Inggris** (seperti sekarang).
- **LLM bebas** (dijalankan sendiri). Disiapkan: prompt, file yang dilampirkan, dan format output.
- **Penyamaran:** input untuk LLM tidak memuat nama, NIP, jabatan, divisi, atau demografi. **Nama orang di dalam teks kutipan disamarkan** (ditemukan 35 kutipan dengan sapaan + nama, misalnya "Pak X", dan beberapa menyebut nama peserta). Diganti jadi `[NAMA]`, atau `[ATASAN]` / `[REKAN]` kalau perannya jelas dari kalimat. Dikerjakan di notebook 3 (otomatis), lalu daftar penggantiannya dicek manual sebelum dikirim ke LLM.
- **Hanya dari sumber yang diberikan (anti-halusinasi):** setiap prompt menegaskan bahwa LLM **hanya boleh memakai file yang dilampirkan**. Tidak boleh memakai pengetahuan umum, paper lain, atau data di luar lampiran. Tidak boleh mengarang kutipan, ID, nama paper, atau nomor halaman. Kalau bukti tidak ada di lampiran, LLM wajib menulis "tidak ada bukti di sumber" alih-alih menebak. Validasi di notebook 3 mengecek ulang semua ID dan rujukan.
- **Referensi wajib:** setiap baris output LLM harus punya `kutipan_id` (klaim data) dan/atau `lit_id` + halaman (klaim literatur). Baris tanpa referensi atau dengan referensi tidak valid dibuang saat validasi.
- **Angka dihitung Python**, bukan LLM (jumlah peserta, sebaran ke tema, Gain/Pain/Need).
- **Sub-tema:** target sekitar 20–35 sub-tema total, masing-masing didukung minimal 2 peserta. Kalau kurang, digabung ke sub-tema terdekat atau dicatat sebagai "lainnya".
- **Hasil LLM disimpan dan direview**, tidak dibuat ulang setiap kali notebook dijalankan.

## Alur kerja

| # | Langkah | Dijalankan oleh | Input | Output |
|---|---|---|---|---|
| 0 | Siapkan input: buang kolom identitas, samarkan nama di kutipan, ekspor definisi tema | Notebook 3, bagian 3.1 | `evp_clean.csv`, Legend | `data/llm_input/llm_kutipan.csv`, `llm_tema_definisi.csv`, daftar penyamaran untuk dicek |
| 1 | **Ekstrak dimensi literatur** | LLM (prompt 1) | 8 PDF | `lit_dimensi.csv` |
| 2 | **Open coding**: 1–3 sub-topik per kutipan, **tanpa melihat 6 tema** (dibagi ±4 batch) | LLM (prompt 2) | `llm_kutipan.csv`: `kutipan_id`, `kelompok_pertanyaan`, `kutipan` (teks lengkap, sudah disamarkan). **Tanpa** kolom tema dan tipe | `subtopik_kutipan_batchN.csv` |
| 3 | **Satukan sub-topik** jadi daftar sub-tema | LLM (prompt 3) | Daftar sub-topik + frekuensi (dihitung Python) | `subtema_master.csv` |
| ✋ | **Review 1:** cek nama dan definisi sub-tema | Manusia | `subtema_master.csv` | Revisi kalau perlu |
| 4 | **Pemetaan** sub-tema → 6 tema dan → dimensi literatur | LLM (prompt 4) | `subtema_master.csv`, `llm_tema_definisi.csv`, `lit_dimensi.csv` | `pemetaan_subtema.csv` |
| ✋ | **Review 2:** cek pemetaan | Manusia | `pemetaan_subtema.csv` | Revisi kalau perlu |
| 5 | **Hitung bukti** | Notebook 3, bagian 3.2 | Semua output + `evp_clean.csv` | `bukti_tema.csv` |
| 6 | **Rekomendasi per tema** | LLM (prompt 5) | `bukti_tema.csv`, `contoh_kutipan_subtema.csv`, `pemetaan_subtema.csv`, `subtema_master.csv`, `lit_dimensi.csv`, `llm_tema_definisi.csv`, `llm_behavior_matrix.csv` | `rekomendasi_tema.csv` |
| 7 | **Validasi** (ID, referensi, angka) dan siapkan file untuk dashboard | Notebook 3, bagian 3.2 | Semua output | File final + laporan validasi |

## Format output (garis besar)

| File | Kolom utama |
|---|---|
| `lit_dimensi.csv` | `lit_id`, `paper`, `tahun`, `dimensi`, `definisi`, `contoh_atribut`, `halaman` |
| `subtopik_kutipan_batchN.csv` | `kutipan_id`, `subtopik`, `alasan_singkat` |
| `subtema_master.csv` | `subtema_id`, `subtema`, `definisi`, `anggota_subtopik` |
| `pemetaan_subtema.csv` | `subtema_id`, `kecocokan` (Cocok / Ambigu / Tanpa rumah), `tema_utama`, `tema_alternatif`, `lit_id`, `alasan`, `referensi` |
| `bukti_tema.csv` | per sub-tema: `peserta`, `kutipan`, sebaran ke tema tim, Gain/Pain/Need |
| `rekomendasi_tema.csv` | `tema`, `keputusan`, `usulan` (nama/definisi/sub-tema baru), `alasan`, `bukti_kutipan_id`, `bukti_angka`, `referensi_literatur` (lit_id + halaman), `keyakinan` |

Detail kolom dan contoh baris ditulis di masing-masing file prompt.

## Letak file

| Isi | Folder |
|---|---|
| Prompt (instruksi + file yang dilampirkan + format output) | `docs/prompts/` (satu file per prompt) |
| Input untuk LLM | `data/llm_input/` |
| Output LLM (disimpan manual) | `data/llm_output/` |
| Hasil final untuk dashboard | `data/processed/` (misalnya `evp_subtema_kutipan.csv`, `evp_rekomendasi_tema.csv`) |
| Notebook 3 | `notebooks/evaluasi_tema_evp.ipynb`, terpisah dari notebook 1. **Bagian 3.1 Pembuatan input** (buang identitas, penyamaran nama + daftar untuk dicek, ekspor definisi tema, bagi batch). **Bagian 3.2 Evaluasi** (gabung output LLM, hitung bukti, validasi ID dan referensi, simpan file final untuk dashboard) |

## Halaman Detail EVP

**Filter halaman:** Segmen dan Tema saja (berbeda dari Ringkasan EVP; Divisi, Generasi, dan Masa kerja tidak dipakai karena n terlalu kecil).

| Komponen | Isi | Sifat |
|---|---|---|
| Peta cakupan | Matriks 6 tema × dimensi literatur | Statis |
| Isi tiap tema | Tema → sub-tema → jumlah peserta → Gain/Pain/Need → contoh kutipan | **Dinamis** (`evp_subtema_kutipan.csv` dihubungkan ke `evp_clean` lewat `kutipan_id`, ikut filter Segmen dan Tema) |
| Topik tanpa rumah | Sub-tema yang tidak cocok ke tema mana pun + jumlah peserta + tersebar ke tema apa | Statis |
| Rekomendasi per tema | Keputusan + usulan + alasan + referensi data dan literatur, diberi label "dihasilkan dengan bantuan AI, sudah direview" | Statis |

## Yang masih perlu dipastikan

1. **Izin memakai LLM untuk data wawancara** dari manager, walaupun input sudah disamarkan.
2. **Siapa yang meminta dan keputusan apa yang akan diambil.** Apakah tema akan direvisi sebelum EVP difinalkan, atau hanya catatan.
3. **Sumber definisi tema.** Hanya sheet Legend Coding, atau ada dokumen definisi lain dari tim.
