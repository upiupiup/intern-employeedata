"""Bangun src/eos_data.js dan src/evp_data.js dari data/processed/ untuk mockup dashboard.

Jalankan dari root project:  python src/build_data.py
"""

import ast
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "processed" / "eos_2025_clean.csv"
OUT = ROOT / "src" / "eos_data.js"

ORDER = {
    "job": [
        "Factory Division",
        "SFM Division",
        "FAT (Fin., Acc., Tax) Division",
        "HR Division",
        "WIM - Filter",
        "Others",
        "Marketing Division",
        "IT Division",
    ],
    "level": [
        "Borongan",
        "Harian",
        "Mingguan",
        "Non Staff",
        "Staff/Supervisor",
        "Manager",
    ],
    "lama": ["< 3 tahun", "3 - 6 tahun", "7 - 9 tahun", "≥ 10 tahun"],
    "umur": ["18-28 tahun", "29-44 tahun", "≥ 45 tahun"],
    "sumber": ["App", "Gform"],
}
TEMA = {
    "Kejelasan Arah & Keputusan": [4, 6, 20, 21],
    "Dukungan Atasan": [9, 12, 15],
    "Rekognisi & Kompensasi": [3, 19, 23],
    "Beban Kerja & WLB": [2, 16],
    "Karier & Pengembangan": [1, 11, 17, 18],
    "Budaya & Kolaborasi": [5, 7, 13, 14, 24],
    "Fasilitas": [22],
    "Engagement": [8, 10],
}
LABEL = {  # label pendek untuk chart
    1: "Kesempatan mengembangkan diri",
    2: "Beban kerja dibagi adil",
    3: "Pengakuan atas prestasi",
    4: "Tahu strategi atasan",
    5: "Lingkungan inklusif",
    6: "Keputusan efektif & efisien",
    7: "Peraturan ditaati semua",
    8: "Bangga jadi bagian Wismilak",
    9: "Terbuka menyampaikan saran",
    10: "Tidak berpikir untuk keluar",
    11: "Peluang karier bagus",
    12: "Atasan memotivasi",
    13: "Didorong berinisiatif",
    14: "Didukung rekan/divisi lain",
    15: "Didukung atasan langsung",
    16: "Keseimbangan kerja-pribadi",
    17: "Pekerjaan sesuai kemampuan",
    18: "Kesempatan kerja penting",
    19: "Upah sesuai kontribusi",
    20: "Boleh ambil keputusan",
    21: "Pernah membaca 6 SDG",
    22: "Peralatan & fasilitas memadai",
    23: "Tunjangan mencukupi",
    24: "Mudah berbagi pendapat",
}
JOB_SHORT = {
    "FAT (Fin., Acc., Tax) Division": "FAT",
    "Factory Division": "Factory",
    "SFM Division": "SFM",
    "HR Division": "HR",
    "IT Division": "IT",
    "Marketing Division": "Marketing",
    "WIM - Filter": "WIM-Filter",
    "Others": "Others",
}
TIDAK_ADA = "Lainnya / Tidak Ada Saran"

df = pd.read_csv(SRC)
stmt = df.drop_duplicates("no_q").set_index("no_q")["Statement"].sort_index()
wide = df.pivot(index="Responden", columns="no_q", values="Score")
resp = df.drop_duplicates("Responden").set_index("Responden").loc[wide.index]

kat_all = sorted(
    {
        k
        for lst in resp["kategori_list"].map(ast.literal_eval)
        for k in lst
        if k != TIDAK_ADA
    }
)

rows = []
for rid, r in resp.iterrows():
    kats = [
        kat_all.index(k) for k in ast.literal_eval(r["kategori_list"]) if k != TIDAK_ADA
    ]
    rows.append(
        [
            ORDER["job"].index(r["job"]),
            ORDER["level"].index(r["level"]),
            ORDER["lama"].index(r["lama"]),
            ORDER["umur"].index(r["umur"]),
            ORDER["sumber"].index(r["sumber"]),
            "".join(str(int(v)) for v in wide.loc[rid].values),
            kats,
            r["usul"] if bool(r["usul_valid"]) and kats else "",
        ]
    )

data = {
    "dims": {**ORDER, "jobShort": [JOB_SHORT[j] for j in ORDER["job"]]},
    "questions": [
        {"no": int(n), "label": LABEL[int(n)], "text": s} for n, s in stmt.items()
    ],
    "tema": TEMA,
    "kategori": kat_all,
    "rows": rows,
    "meta": {"removed": 412, "source": "data/processed/eos_2025_clean.csv"},
}
OUT.write_text(
    "window.EOS = "
    + json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    + ";\n",
    encoding="utf-8",
)
print(f"Tersimpan {OUT} | responden={len(rows)} | {OUT.stat().st_size / 1024:.0f} KB")


# ============================ EVP ============================
EVP_SRC = ROOT / "data" / "processed" / "evp_clean.csv"
EVP_OUT = ROOT / "src" / "evp_data.js"

EVP_ORDER = {
    "segment": [
        "New Joiner",
        "New Generation Staff–Supervisor–Manager",
        "HiPo & HiPerformer Staff–Supervisor",
        "HiPo & HiPerformer Managers",
    ],
    "divisi": [
        "Factory",
        "Sales Field Marketing",
        "FAT",
        "HR",
        "WIM - Filter",
        "Marketing",
        "IT",
    ],
    "gen": ["Gen X", "Gen Y", "Gen Z"],
    "lama": ORDER["lama"],
    "tipe": ["Gain", "Pain", "Need"],
    "tema": [
        "Stability & Heritage",
        "Growth & Learning",
        "Culture & Leadership",
        "Reward & Fairness",
        "Innovation & Process",
        "Wellbeing & Flexibility",
    ],
    # urutan dropdown = alur wawancara
    "kelompok": [
        "Alasan join",
        "Alasan stay",
        "Tidak betah",
        "3 hal penting",
        "Keluhan lain",
        "Ekspektasi awal & keraguan",
        "Kelebihan Wismilak",
        "Citra Wismilak",
        "Employer brand yang jujur",
        "Yang jangan di-overclaim",
        "Profil yang cocok",
        "Perilaku atasan",
        "Proses yang menghambat",
        "Penghargaan yang bermakna",
        "Talenta berprestasi",
        "Untuk Gen Y/Z",
        "Aspirasi karier & preferensi",
        "Lainnya",
    ],
}
SEG_SHORT = ["New Joiner", "New Gen", "HiPo Staff–Spv", "HiPo Manager"]
DIV_SHORT = {"Sales Field Marketing": "SFM", "WIM - Filter": "WIM-Filter"}
# Target per segmen = jumlah √ di sheet Interviewee (notebook EVP, bagian "Cakupan segmen"); 101 kandidat
SEG_TARGET = [18, 25, 34, 24]
# Definisi tema dari sheet "Legend Coding" (EVP_Interview.xlsx), untuk tooltip
LEGEND = {
    "Stability & Heritage": {
        "cakupan": "Perusahaan stabil, sejarah panjang, brand awareness",
        "point": "Trusted company, established, legacy",
        "resiko": "Too traditional",
    },
    "Growth & Learning": {
        "cakupan": "Belajar, career growth, program pengembangan, onboarding",
        "point": "Exposure, learning, opportunity",
        "resiko": "Growth clarity",
    },
    "Culture & Leadership": {
        "cakupan": "Kekeluargaan, tidak ada sekat, atasan supportif, kepercayaan",
        "point": "Trust, connection, support",
        "resiko": "Depending on manager",
    },
    "Reward & Fairness": {
        "cakupan": "Salary, benefit, insentif, apresiasi, keadilan, promosi",
        "point": None,
        "resiko": None,
    },
    "Innovation & Process": {
        "cakupan": "Inovasi, teknologi/digitalisasi, efisiensi administrasi",
        "point": None,
        "resiko": None,
    },
    "Wellbeing & Flexibility": {
        "cakupan": "Jam kerja, beban kerja, kesehatan, fleksibilitas",
        "point": None,
        "resiko": None,
    },
}

evp = pd.read_csv(EVP_SRC)
quotes = (
    evp.drop_duplicates("kutipan_id").set_index("kutipan_id")["kutipan"].sort_index()
)
idx = lambda k, v: EVP_ORDER[k].index(v) if pd.notna(v) else -1

# Gabungkan coding sub-topik untuk drill-down detail EVP.
SUBTOPIK_DIR = ROOT / "data" / "llm_output"
subtopik_parts = [
    pd.read_csv(SUBTOPIK_DIR / f"subtopik_kutipan_batch{i}.csv")
    for i in range(1, 5)
]
subtopik = pd.concat(subtopik_parts, ignore_index=True)

subtema_master = pd.read_csv(SUBTOPIK_DIR / "subtema_master.csv")
subtema_defs = {}
subtopik_to_subtema = {}
for r in subtema_master.itertuples():
    subtema_defs[r.subtema_id] = {
        "name": r.subtema,
        "definition": r.definisi,
    }
    for member in str(r.anggota_subtopik).split(";"):
        subtopik_to_subtema[member.strip().lower()] = r.subtema_id

# [kutipan_id, subtopik] dapat memiliki >1 baris; semua coding pada kutipan
# diwariskan ke row EVP sehingga filter detail mengikuti segmen/divisi/tipe.
subtopik_lookup = subtopik.merge(
    subtema_master[["subtema_id", "anggota_subtopik"]],
    how="cross",
)
subtopik_lookup = subtopik_lookup[
    subtopik_lookup.apply(
        lambda r: r.subtopik.lower().strip() in [
            x.strip().lower()
            for x in str(r.anggota_subtopik).split(";")
        ],
        axis=1,
    )
][["kutipan_id", "subtopik", "subtema_id"]].drop_duplicates()

subtema_by_quote = (
    subtopik_lookup.groupby("kutipan_id", sort=False)["subtema_id"]
    .apply(list)
    .to_dict()
)
SUBTEMA_ORDER = subtema_master["subtema_id"].tolist()

evp_rows = [
    (
        [
            int(r.no),
            idx("segment", r.segment),
            idx("divisi", r.divisi),
            idx("gen", r.gen),
            idx("lama", r.lama),
            idx("tipe", r.tipe),
            idx("tema", r.tema),
            idx("kelompok", r.kelompok_pertanyaan),
            int(r.kutipan_id) - 1,
        ]
        + [
            SUBTEMA_ORDER.index(s)
            for s in subtema_by_quote.get(r.kutipan_id, [])
        ]
    )
    for r in evp.itertuples()
]

# Konten tulisan tangan halaman Detail EVP (juga dipakai sebagai tabel lookup di Looker Studio).
CURATED = ROOT / "data" / "curated"
narasi = pd.read_csv(CURATED / "evp_narasi.csv").set_index("tema")
tema_subtema = pd.read_csv(CURATED / "evp_tema_subtema.csv")
kutipan_terpilih = pd.read_csv(CURATED / "evp_kutipan_terpilih.csv")

evp_data = {
    "dims": {
        **EVP_ORDER,
        "segShort": SEG_SHORT,
        "divShort": [DIV_SHORT.get(d, d) for d in EVP_ORDER["divisi"]],
    },
    "segTarget": SEG_TARGET,
    "legend": LEGEND,
    "quotes": quotes.tolist(),
    "subtema": [
        {
            "id": r.subtema_id,
            "name": r.subtema,
            "definition": r.definisi,
        }
        for r in subtema_master.itertuples()
    ],
    "narasi": {
        t: {
            "kesimpulan": r.kesimpulan,
            "pimpinan": r.implikasi_pimpinan,
            "hr": r.tindak_lanjut_hr,
        }
        for t, r in narasi.iterrows()
    },
    "detailMap": {
        t: g["subtema_id"].tolist() for t, g in tema_subtema.groupby("tema", sort=False)
    },
    # [tema, subtema_id, kutipan_idx]
    "pilihan": [
        [r.tema, r.subtema_id, int(r.kutipan_id) - 1]
        for r in kutipan_terpilih.itertuples()
    ],
    # [no, segment, divisi, gen, lama, tipe, tema, kelompok, kutipan_idx, subtema...]
    "rows": evp_rows,
    "meta": {"target": sum(SEG_TARGET), "source": "data/processed/evp_clean.csv"},
}
EVP_OUT.write_text(
    "window.EVP = "
    + json.dumps(evp_data, ensure_ascii=False, separators=(",", ":"))
    + ";\n",
    encoding="utf-8",
)
print(
    f"Tersimpan {EVP_OUT} | peserta={evp['no'].nunique()} | coding={len(evp_rows)} | {EVP_OUT.stat().st_size / 1024:.0f} KB"
)
