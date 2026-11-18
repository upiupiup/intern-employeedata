# Prompt Evaluasi Kerangka Tema EVP

Urutan menjalankan prompt. Rencana lengkap ada di `docs/rencana_evaluasi_tema_evp.md`.

| Urutan | Prompt | Lampirkan | Simpan output sebagai | Setelah itu |
|---|---|---|---|---|
| 0 | (notebook 3, bagian 3.1) | – | – | **Cek `data/llm_input/cek_penyamaran.csv`** sebelum mengirim kutipan ke LLM |
| 1 | [prompt_1_literatur.md](prompt_1_literatur.md) | 8 PDF dari `data/paper/` | `data/llm_output/lit_dimensi.csv` | Jalankan notebook 3, langkah 1 (cek kutipan paper) |
| 2 | [prompt_2_open_coding.md](prompt_2_open_coding.md) | `llm_kutipan_batch1.csv` … `batch4.csv` (satu per percakapan/giliran) | `data/llm_output/subtopik_kutipan_batch1.csv` … `batch4.csv` | Jalankan notebook 3, langkah 2 (membuat `subtopik_frekuensi.csv`) |
| 3 | [prompt_3_subtema.md](prompt_3_subtema.md) | `data/llm_input/subtopik_frekuensi.csv` | `data/llm_output/subtema_master.csv` | Notebook 3 langkah 3, lalu **✋ Review 1** |
| 4 | [prompt_4_pemetaan.md](prompt_4_pemetaan.md) | `subtema_master.csv`, `llm_tema_definisi.csv`, `lit_dimensi.csv` | `data/llm_output/pemetaan_subtema.csv` | Notebook 3 langkah 4, lalu **✋ Review 2**, lalu langkah 5 (membuat `bukti_tema.csv` dan `contoh_kutipan_subtema.csv`) |
| 5 | [prompt_5_rekomendasi.md](prompt_5_rekomendasi.md) | `bukti_tema.csv`, `contoh_kutipan_subtema.csv`, `pemetaan_subtema.csv`, `subtema_master.csv`, `lit_dimensi.csv`, `llm_tema_definisi.csv`, `llm_behavior_matrix.csv` | `data/llm_output/rekomendasi_tema.csv` | Notebook 3 langkah 6 + simpan file final |

## Aturan umum untuk semua prompt

- Salin bagian **"Prompt"** di tiap file apa adanya, lalu lampirkan file yang disebut.
- Minta output **dalam format CSV** (pemisah koma, teks yang mengandung koma diberi tanda kutip `"`). Simpan dengan encoding UTF-8 dan nama file persis seperti di tabel.
- Kalau output terpotong karena terlalu panjang, minta LLM **melanjutkan dari baris terakhir** tanpa mengulang header, lalu gabungkan.
- **Jangan mengedit isi output secara manual**, kecuali saat review (✋). Kalau diedit, catat di kolom `catatan_review` (tambahkan kolom ini kalau perlu).
- Semua ID dan rujukan dicek otomatis di notebook 3. Baris yang tidak lolos validasi tidak dipakai di dashboard.
