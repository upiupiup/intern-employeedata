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
- 

FORMAT OUTPUT: CSV dengan kolom:
kutipan_id,subtopik,alasan_singkat

- Satu baris per pasangan kutipan–sub-topik (kutipan dengan 3 sub-topik = 3 baris).
- alasan_singkat: maks. 15 kata, menyebut kata/frasa di kutipan yang menjadi dasar sub-topik.
- SEMUA kutipan_id di file harus muncul minimal satu kali.

Tampilkan hanya CSV, tanpa penjelasan tambahan. Kalau terpotong, saya akan meminta lanjutan.
```

**Daftar label sebelumnya** (isi untuk batch 2–4; ambil kolom `subtopik` unik dari output batch sebelumnya):
adaptasi awal kerja
alasan karyawan resign
alur persetujuan berlapis
ambisi karier
apresiasi dan pengakuan
beban kerja
budaya kekeluargaan
budaya kerja berstandar
budaya penyelesaian masalah
budaya senioritas
cara kerja tradisional
citra perusahaan
digitalisasi proses kerja
dukungan atasan
dukungan atasan dan rekan kerja
dukungan lingkungan kerja
dukungan rekan kerja
efektivitas meeting
eksistensi perusahaan
etika profesional kerja
fasilitas kerja
fasilitas smoking room
fleksibilitas kerja
fokus pekerjaan saat ini
gaji dan benefit
gaya pengawasan atasan
hambatan kerja
hubungan dengan senior
inovasi perusahaan
inovasi produk
isi pekerjaan
jam kerja
keadilan perlakuan
kebijakan asuransi
kebijakan hari kerja
kebutuhan hidup
kebutuhan inovasi
kebutuhan lembur kerja
kecepatan kenaikan karier
kecepatan pengembangan sistem
kecepatan perubahan
kecocokan dengan pekerjaan
kecocokan tim kerja
kedekatan dengan atasan
kedekatan emosional dengan perusahaan
kegiatan di luar pekerjaan
kejelasan alur kerja
kejelasan deskripsi pekerjaan
kejelasan struktur organisasi
kenaikan jabatan
kenyamanan lingkungan kerja
kepercayaan dari atasan
keputusan manajemen
keragaman unit bisnis
keseimbangan kerja dan hidup
kesejahteraan karyawan
kesempatan belajar
kesesuaian ide dengan bisnis
kesesuaian latar keilmuan
kesiapan menghadapi masalah
kesiapan naik posisi
kesuksesan bersama
keterbukaan terhadap ide
keterbukaan terhadap perubahan
keterlibatan audit ISO
keterlibatan dalam QCC
ketersediaan posisi kosong
kompetensi sumber daya manusia
komposisi usia karyawan
komunikasi dalam revisi
konflik internal tim
konsistensi citra perusahaan
konsistensi kerja
koordinasi antar fungsi
koordinasi dengan atasan dan tim
kreativitas kerja
kualitas produk
lokasi kerja
loyalitas karyawan
motivasi mencari pengalaman baru
nilai integritas
pelatihan karyawan
peluang branding marketing
peluang pengembangan karier
pencapaian kinerja
pendekatan HR
pengalaman magang sebelumnya
pengalaman proyek eksternal
pengelolaan bawahan
pengembangan kemampuan kepemimpinan
pengenalan perusahaan di masyarakat
penugasan proyek
perbandingan dengan perusahaan lain
perkembangan perusahaan
perpindahan entitas kerja
pertimbangan fresh graduate
produk perusahaan
program pendidikan lanjutan
prosedur kerja dan otorisasi
proses administrasi
proses onboarding
rasa bangga dan memiliki
regenerasi karyawan
relasi antar karyawan
risiko pekerjaan
rotasi antar brand
rotasi posisi
ruang eksplorasi
sikap disiplin kerja
sikap fleksibel karyawan
sikap karyawan
sikap kerja profesional
sikap menerima orang baru
sikap mengayomi
sistem jam kerja
sistem job grade
solidaritas tim
sosialisasi sistem baru
stabilitas pekerjaan
stabilitas perusahaan
standar kerja
standar kompetensi rekrutmen
sulitnya mencari kerja
tanggung jawab kerja
tantangan lingkup pekerjaan
tantangan pekerjaan
tekanan kerja
tren produk
tugas panel produk
tujuan kerja
ukuran perusahaan
umpan balik dan arahan atasan
variasi pekerjaan
wadah penyampaian ide
waktu handover
warisan sejarah perusahaan
akses komunikasi dengan atasan
arah pengambilan keputusan
arah perusahaan
budaya berbagi ilmu
budaya kolaborasi
budaya perbaikan berkelanjutan
daya saing perusahaan
fasilitas katering
jalur masuk perusahaan
karakter generasi Z
kebijakan bebas merokok
kedekatan dengan orang tua
keinginan memperdalam keahlian
kejelasan arah strategi
kejelasan jenjang karier
keragaman karakter orang
keraguan keputusan bergabung
kesamaan persepsi antar tim
kesempatan berinovasi
kesenjangan pengetahuan
kesesuaian ekspektasi kerja
keteladanan atasan
keterbatasan sumber daya
komunikasi antar generasi
komunikasi atasan
komunikasi kondisi perusahaan
motivasi kerja
nilai perusahaan
pendelegasian wewenang
pengembangan wilayah pemasaran
pengendalian emosi
pengurangan jumlah karyawan
pergantian atasan
perkembangan unit kerja
pertimbangan usia untuk pindah
perubahan peraturan eksternal
prioritas permintaan urgent
relasi dengan agen
tingkat turnover
transparansi rentang gaji
kebijakan seragam kerja
kecepatan pengambilan keputusan
kejujuran informasi perusahaan
kemampuan komunikasi karyawan
kualitas kepemimpinan antar fungsi
objektivitas penilaian kinerja
pembagian tugas antar divisi
perencanaan peluncuran produk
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
