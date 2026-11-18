# Prompt 1: Ekstrak dimensi EVP dari literatur

**Lampirkan:** 8 PDF dari `data/paper/`
**Simpan output sebagai:** `data/llm_output/lit_dimensi.csv`

## Prompt

```
Kamu adalah asisten riset HR. Tugasmu mengekstrak dimensi/atribut Employee Value Proposition (EVP) atau employer attractiveness dari 8 paper yang saya lampirkan.

ATURAN SUMBER (WAJIB):
- Gunakan HANYA isi 8 PDF yang dilampirkan. Jangan memakai pengetahuan umum, paper lain, framework lain, atau sumber di luar lampiran, walaupun kamu mengetahuinya.
- Jangan mengarang nama paper, tahun, dimensi, definisi, maupun nomor halaman.
- Setiap baris wajib punya "kutipan_singkat" yang disalin PERSIS (kata demi kata) dari paper, 8–25 kata, dari halaman yang kamu sebut. Kutipan ini akan dicek otomatis ke teks PDF.
- Kalau sebuah paper tidak menyebut dimensi secara eksplisit, ambil hanya kategori yang benar-benar ditulis di paper itu. Jangan menyimpulkan sendiri.

YANG DIEKSTRAK:
- Setiap dimensi/kategori/pilar/faktor EVP atau employer attractiveness yang disebut di paper (misalnya dimensi skala, faktor hasil analisis, kategori EVP, pilar EVP perusahaan).
- Kalau paper memiliki atribut/sub-kategori di bawah dimensi (misalnya daftar atribut di tabel), tulis contohnya di kolom "contoh_atribut".
- Kalau paper mengusulkan dimensi tambahan atau baru, tandai di kolom "jenis" sebagai "usulan baru".

FORMAT OUTPUT: CSV dengan kolom berikut (pemisah koma, teks berkoma diberi tanda kutip):
lit_id,paper,tahun,framework,dimensi,jenis,definisi,contoh_atribut,halaman,kutipan_singkat

Keterangan kolom:
- lit_id: L01, L02, ... (urut, unik)
- paper: nama belakang penulis pertama + "et al." kalau penulis > 1 (contoh: "Berthon et al.")
- tahun: tahun terbit sesuai paper
- framework: nama framework/skala/model yang dipakai paper (contoh: "EmpAt scale", "4 pilar EVP Telkom")
- dimensi: nama dimensi sesuai paper (bahasa asli paper)
- jenis: "dimensi utama" / "sub-dimensi" / "usulan baru"
- definisi: parafrase singkat definisi dimensi menurut paper, bahasa Indonesia, maks. 30 kata
- contoh_atribut: contoh atribut/item dari paper, dipisah titik koma (;), boleh kosong
- halaman: nomor halaman PDF (urutan halaman di file, halaman pertama file = 1)
- kutipan_singkat: kalimat/frasa persis dari paper (8–25 kata) yang mendukung baris ini

Tampilkan hanya CSV, tanpa penjelasan tambahan.
```

## Contoh baris (hanya ilustrasi format)

```
lit_id,paper,tahun,framework,dimensi,jenis,definisi,contoh_atribut,halaman,kutipan_singkat
L01,Berthon et al.,2005,EmpAt scale,Interest value,dimensi utama,"Daya tarik pekerjaan yang menarik, praktik kerja baru, dan pemanfaatan kreativitas karyawan",exciting work environment;novel work practices,13,"assesses the extent to which an individual is attracted to an employer that provides an exciting work environment"
```

## Setelah disimpan
Jalankan notebook 3, **langkah 1**. Notebook mengecek apakah setiap `kutipan_singkat` benar-benar ada di halaman paper yang disebut (status `ok` / `ada, beda halaman` / `TIDAK DITEMUKAN`). Baris yang tidak ditemukan perlu diperbaiki atau dibuang.
