# Tutorial: Membuat halaman Detail EVP di Looker Studio

Panduan langkah demi langkah untuk membuat halaman **Detail EVP** di Looker Studio (Google Data Studio), mengikuti mockup di `src/dashboard_mockup.html`.

> Catatan: langkah ini disusun dari rancangan mockup dan rumusnya sudah dicek di Python, tetapi belum diuji langsung di antarmuka Looker Studio. Nama menu bisa sedikit berbeda.

## Gambaran halaman

Satu halaman dengan satu dropdown tema. Semua komponen ikut tema yang dipilih.

| # | Komponen | Tipe di Looker |
|---|---|---|
| 1 | Pilih tema | Drop-down list (control) |
| 2 | Status tema | Table (1 metrik) |
| 3 | Gain, Pain, Need, Peserta, Alasan bertahan, Alasan tidak betah | 6 Scorecard |
| 4 | Sub-tema: kuat atau perlu diperbaiki | Table |
| 5 | Pain per segmen | Bar chart (horizontal) |
| 6 | Kutipan terpilih | Table |

Semua angka berasal dari data. Tidak ada teks kesimpulan.

## 0. Persiapan data

Sumber: `data/processed/evp_clean.csv`. Looker tidak punya kolom sub-tema, jadi buat file ekspor dulu:

```
python src/build_data.py
python src/export_looker_evp.py
```

Hasilnya `data/looker/evp_looker.csv` (1.389 baris). Isinya:

- Kolom asli `evp_clean.csv`: `no`, `divisi`, `penempatan`, `segment`, `umur`, `gen`, `lama`, `range`, `kutipan_id`, `topik`, `kelompok_pertanyaan`, `kutipan`, `tipe`, `tema`.
- Kolom tambahan: `coding_id`, `subtema`, `kutipan_terpilih` (bernilai `Ya` pada 43 kutipan terpilih).
- Kolom identitas (`nip`, `nama`, `jabatan`, `departemen`, `usia`, `yos`, `interviewer`) **dibuang** supaya dashboard tetap anonim.

Aturan data yang perlu diketahui:

- Satu coding yang punya dua sub-tema muncul di dua baris. Semua hitungan harus memakai `COUNT_DISTINCT(coding_id)`, **bukan** Record Count.
- Kolom `subtema` hanya terisi untuk sub-tema yang (a) sesuai pemetaan di `data/curated/evp_tema_subtema.csv` dan (b) disebut oleh minimal 8 peserta pada tema tersebut. Selebihnya kosong.
- Halaman memakai enam tema yang ada di `evp_clean.csv`. "Job Content & Challenge" belum dimasukkan karena belum diputuskan.

## 1. Hubungkan data

1. Buka sheets.new, lalu **File → Import → Upload** `evp_looker.csv` → pilih "Replace spreadsheet".
2. Buka lookerstudio.google.com → **Create → Report** → pilih konektor **Google Sheets** → pilih sheet tadi → **Add**.
3. Di **Edit data source**, ubah tipe `coding_id` dan `no` menjadi **Text**. Kalau tetap Number, Looker akan menjumlahkannya.

### Kalau laporan sudah memakai `evp_clean.csv` (halaman ringkasan)

Jangan mengganti data source yang lama. `evp_looker.csv` punya 1.389 baris (coding dengan dua sub-tema muncul dua kali) sedangkan `evp_clean.csv` 1.121 baris, sehingga chart ringkasan yang memakai Record Count akan berubah angkanya. Tambahkan data source kedua khusus halaman Detail:

1. Di laporan yang sudah ada: **Resource → Manage added data sources → Add a data source** → Google Sheets → pilih sheet `evp_looker` → beri nama, misalnya "EVP Detail".
2. Lakukan langkah 3 di atas (ubah tipe ke Text) dan buat calculated field di section 2 **pada data source baru ini saja**.
3. Tambah halaman baru untuk Detail. Pada setiap komponen dan kontrol tema di halaman itu, pastikan **Data source** di panel Setup adalah "EVP Detail". Komponen baru sering otomatis memakai data source terakhir yang dipakai.
4. Halaman ringkasan tetap memakai `evp_clean` dan tidak berubah.

Kontrol tema hanya memfilter komponen yang memakai data source yang sama, jadi kontrol di halaman Detail harus berasal dari "EVP Detail". Kalau kelak ingin satu data source untuk semua halaman, semua metrik di ringkasan perlu diubah menjadi `COUNT_DISTINCT(coding_id)`.

`evp_clean.csv` memuat nama dan NIP. Pastikan kolom itu tidak dipakai di chart dan tidak terlihat oleh pembaca laporan.

## 2. Buat calculated field

Di data source, pilih **Add a field**. Pakai rumus lengkap (tidak merujuk field kalkulasi lain) supaya aman.

| Nama field | Rumus |
|---|---|
| Peserta | `COUNT_DISTINCT(no)` |
| Peserta % | `COUNT_DISTINCT(no) / 48` |
| Gain % | `COUNT_DISTINCT(CASE WHEN tipe = "Gain" THEN coding_id END) / COUNT_DISTINCT(coding_id)` |
| Pain % | `COUNT_DISTINCT(CASE WHEN tipe = "Pain" THEN coding_id END) / COUNT_DISTINCT(coding_id)` |
| Need % | `COUNT_DISTINCT(CASE WHEN tipe = "Need" THEN coding_id END) / COUNT_DISTINCT(coding_id)` |
| Alasan bertahan | `COUNT_DISTINCT(CASE WHEN kelompok_pertanyaan = "Alasan stay" AND tipe = "Gain" THEN no END)` |
| Alasan tidak betah | `COUNT_DISTINCT(CASE WHEN kelompok_pertanyaan = "Tidak betah" AND tipe = "Pain" THEN no END)` |
| Status | lihat di bawah |

Rumus **Status** (benchmark tim). Ganti `G` dan `P` dengan rumus Gain % dan Pain % di atas. Kalau Looker mengizinkan merujuk field lain, cukup tulis `` `Gain %` `` dan `` `Pain %` ``.

```
CASE
  WHEN G >= 0.6 AND P <= 0.2 THEN "Healthy / Strength"
  WHEN G >= 0.6 AND P <= 0.3 THEN "Strength with Friction"
  ELSE "Priority Improvement"
END
```

Aturan benchmark: Healthy = Gain ≥ 60% dan Pain ≤ 20% · Strength with Friction = Gain ≥ 60% dan Pain 20–30% · Priority Improvement = Gain < 60% atau Pain > 30%. Teks status boleh diganti menjadi Kuat / Ada gesekan / Prioritas seperti di mockup.

Angka `48` pada Peserta % adalah total peserta wawancara (tetap, tidak ikut filter tema).

## 3. Susun halaman

### 3.1 Kontrol tema
**Add a control → Drop-down list**, field `tema`. Aktifkan **Single select** dan pilih nilai default.

### 3.2 Status tema
**Add a chart → Table**. Metrik: `Status`. Matikan header tabel. Sengaja memakai tabel, bukan scorecard, karena scorecard biasanya tidak menampilkan teks.

### 3.3 Enam scorecard
Satu scorecard per metrik: `Gain %`, `Pain %`, `Need %`, `Peserta`, `Alasan bertahan`, `Alasan tidak betah`.

Warna yang dipakai di mockup: Gain `#2A78D6`, Pain `#E85C3C`, Need abu-abu.

Tambahkan teks kecil manual di bawah kartu: "dari 48 peserta" (Peserta), "dari 29 peserta" (Alasan bertahan), "dari 19 peserta" (Alasan tidak betah). Angka penyebut ini tetap, tidak ikut filter tema.

### 3.4 Tabel sub-tema
**Add a chart → Table.**

- Dimensi: `subtema`.
- Metrik: `Peserta`, `Gain %`, `Pain %`, `Need %`, `Status`.
- Filter (chart-level): **Include → `subtema` → Regexp Match → `.+`**. Ini membuang baris kosong.
- Sort: `Pain %` menurun.
- Style: `Peserta` → tampilkan sebagai **Bar**; `Gain %` dan `Pain %` → **Heatmap**; `Status` → **conditional formatting** (misalnya hijau, kuning, merah).

### 3.5 Bar segmen
**Add a chart → Bar chart (horizontal).**

- Dimensi: `segment`. Metrik: `Pain %`.
- Filter: **Exclude → `segment` → Equal to → `New Gen`** (hanya 2 peserta, terlalu kecil).
- **Style → Reference line → Average**. Ini rata-rata antar segmen, sehingga bisa sedikit berbeda dari Pain tema. Letakkan scorecard `Pain %` di sebelahnya sebagai pembanding.

### 3.6 Kutipan terpilih
**Add a chart → Table.**

- Dimensi: `subtema`, `tipe`, `segment`, `kutipan`.
- Filter: **Include → `kutipan_terpilih` → Equal to → `Ya`**.

## 4. Cek hasil

Pilih tema **Reward & Fairness**. Angka yang benar:

| Item | Nilai |
|---|---|
| Gain / Pain / Need | 52% / 36% / 11% |
| Peserta | 44 |
| Sub-tema "gaji dan benefit" | 36 peserta · Gain 38% · Pain 50% · Status Priority |

Cek tema lain: **Stability & Heritage** → Gain 72%, Pain 6%, Need 22%, 42 peserta.

Kalau angkanya beda, penyebab paling umum:

- `coding_id` atau `no` masih bertipe Number.
- Memakai Record Count, bukan `COUNT_DISTINCT(coding_id)`.
- Filter tema tidak aktif pada komponen tertentu.

## 5. Yang sengaja tidak dibuat

- Callout kalimat "Merata / Menyimpang" di mockup tidak dibuat di Looker. Pembaca cukup membaca bar dan garis rata-rata.
- Kotak teks implikasi untuk pimpinan dan HR. Isinya tersimpan di `data/curated/evp_narasi.csv`, tetapi tidak ditampilkan.

## 6. Perlu diketahui

- Sub-tema berasal dari pengkodean LLM (`data/llm_output/subtopik_kutipan_batch1–4.csv` dan `subtema_master.csv`) dan belum divalidasi manual.
- Sub-tema dan tema dikode terpisah. Hubungannya terbentuk lewat kutipan yang sama, bukan hierarki. Pemilihan sub-tema per tema memakai `data/curated/evp_tema_subtema.csv`.
- Basis data kecil (48 peserta). Baca persentase sub-tema bersama kolom Peserta.
