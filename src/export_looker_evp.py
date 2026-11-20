"""Ekspor data EVP untuk Looker Studio: data/looker/evp_looker.csv

Sumber utama: data/processed/evp_clean.csv (kolom dan nilainya dipertahankan).
Tambahan: coding_id, subtema, kutipan_terpilih. Kolom identitas (nip, nama, jabatan,
departemen, usia, yos, interviewer) dibuang agar dashboard tetap anonim.

Satu baris evp_clean (satu coding) menjadi 1 baris per sub-tema yang tampil di Detail EVP,
atau 1 baris dengan subtema kosong bila tidak ada. Hitung selalu dengan COUNT_DISTINCT(coding_id).
Jalankan dari root project:  python src/export_looker_evp.py   (setelah python src/build_data.py)
"""

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
MIN_PESERTA = 8   # sama dengan halaman Detail EVP di mockup

clean = pd.read_csv(ROOT / "data" / "processed" / "evp_clean.csv", encoding="utf-8-sig")
js = (ROOT / "src" / "evp_data.js").read_text(encoding="utf-8")
E = json.loads(js[js.index("=") + 1 :].strip().rstrip(";"))
rows, SUB = E["rows"], E["subtema"]
SID = {s["id"]: i for i, s in enumerate(SUB)}
TEMA = E["dims"]["tema"]

# evp_data.js dibangun dari evp_clean.csv baris demi baris; pastikan masih sejajar
assert len(rows) == len(clean), "evp_data.js tidak sinkron dengan evp_clean.csv, jalankan build_data.py"
assert (clean["no"].values == [r[0] for r in rows]).all()
assert (clean["kutipan_id"].values - 1 == [r[8] for r in rows]).all()
assert (clean["tema"].values == [TEMA[r[6]] for r in rows]).all()

# sub-tema yang tampil: sesuai pemetaan tema -> sub-tema dan disebut >= MIN_PESERTA peserta
tampil = set()
for tema, ids in E["detailMap"].items():
    te = TEMA.index(tema)
    for sid in ids:
        if len({r[0] for r in rows if r[6] == te and SID[sid] in r[9:]}) >= MIN_PESERTA:
            tampil.add((te, sid))
pilihan = {(p[0], p[1], p[2]) for p in E["pilihan"]}

KEEP = ["no", "divisi", "penempatan", "segment", "umur", "gen", "lama", "range",
        "kutipan_id", "topik", "kelompok_pertanyaan", "kutipan", "tipe", "tema"]
out = []
for i, (row, r) in enumerate(zip(clean[KEEP].to_dict("records"), rows), start=1):
    subs = [SUB[k]["id"] for k in r[9:] if k >= 0 and (r[6], SUB[k]["id"]) in tampil]
    for sid in subs or [None]:
        out.append({"coding_id": i, **row,
                    "subtema": SUB[SID[sid]]["name"] if sid else "",
                    "kutipan_terpilih": "Ya" if sid and (TEMA[r[6]], sid, r[8]) in pilihan else ""})
df = pd.DataFrame(out)
# satu kutipan terpilih hanya tampil sekali per tema + sub-tema
dup = (df["kutipan_terpilih"] == "Ya") & df.duplicated(["tema", "subtema", "kutipan_id", "kutipan_terpilih"])
df.loc[dup, "kutipan_terpilih"] = ""
dest = ROOT / "data" / "looker" / "evp_looker.csv"
df.to_csv(dest, index=False, encoding="utf-8")
print(f"{dest} | baris={len(df)} | coding={df.coding_id.nunique()} | peserta={df['no'].nunique()} | kutipan terpilih={(df.kutipan_terpilih == 'Ya').sum()}")

# cek rumus Looker: Reward & Fairness harus Gain 52 / Pain 36 / Need 11, 44 peserta
t = df[df.tema == "Reward & Fairness"]
n = t.coding_id.nunique()
print({k: round(t[t.tipe == k].coding_id.nunique() / n * 100) for k in ("Gain", "Pain", "Need")}, "peserta", t["no"].nunique())
g = df[df.subtema == "gaji dan benefit"]
n = g.coding_id.nunique()
print("gaji dan benefit: peserta", g["no"].nunique(), "Pain", round(g[g.tipe == "Pain"].coding_id.nunique() / n * 100))
