from pathlib import Path
import numpy as np
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
CSV_PATH = ROOT_DIR / "datasets" / "processed" / "sales_pipeline.csv"

df = pd.read_csv(CSV_PATH)

col_map = {c.lower(): c for c in df.columns}
c_etapa = col_map["etapa"]
c_prob = col_map["probabilidade"]

print("ANTES:")
print(df[c_etapa].value_counts(dropna=False).sort_values(ascending=False))

etapas = [
    "Prospecção",
    "Apresentação",
    "Proposta",
    "Negociação",
    "Fechamento",
]
pesos = [35, 25, 20, 12, 8]

prob_map = {
    "Prospecção": (5, 15),
    "Apresentação": (15, 30),
    "Proposta": (30, 50),
    "Negociação": (50, 75),
    "Fechamento": (75, 100),
}

rng = np.random.default_rng(42)
novas_etapas = rng.choice(etapas, size=len(df), p=[p / 100 for p in pesos])

df[c_etapa] = novas_etapas
df[c_prob] = [
    int(rng.integers(prob_map[etapa][0], prob_map[etapa][1] + 1))
    for etapa in novas_etapas
]

df.to_csv(CSV_PATH, index=False, encoding="utf-8")

print("\nDEPOIS:")
print(df[c_etapa].value_counts(dropna=False).sort_values(ascending=False))
print("\n✅ Arquivo salvo.")