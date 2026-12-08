from pathlib import Path
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
INPUT_PATH = ROOT_DIR / "datasets" / "processed" / "operational_projects_clean.csv"
OUTPUT_PATH = ROOT_DIR / "datasets" / "processed" / "projects_aggregated.csv"

df = pd.read_csv(INPUT_PATH)

col_map = {c.lower(): c for c in df.columns}
c_project_id = col_map["projectid"]
c_projeto = col_map["projeto"]
c_cliente = col_map["cliente"]
c_bu = col_map["bu"]
c_pm = col_map["pm"]
c_horas_orcadas = col_map["horas_orcadas"]
c_horas_reais = col_map["horas_reais"]
c_variancia_horas = col_map["variancia_horas"]

df_proj = (
    df.groupby([c_project_id, c_projeto, c_cliente, c_bu, c_pm], as_index=False)
    .agg(
        Horas_Orcadas=(c_horas_orcadas, "sum"),
        Horas_Reais=(c_horas_reais, "sum"),
        Variancia_Horas=(c_variancia_horas, "sum"),
    )
)

df_proj["Perc_Desvio"] = (
    (df_proj["Variancia_Horas"] / df_proj["Horas_Orcadas"].replace(0, pd.NA)) * 100
).round(1)


def classificar_criticidade(val):
    if pd.isna(val):
        return "Sem Base"
    if val < -15:
        return "Crítico"
    if val < 0:
        return "Atenção"
    return "Normal"


df_proj["Criticidade"] = df_proj["Perc_Desvio"].apply(classificar_criticidade)

df_proj.to_csv(OUTPUT_PATH, index=False, encoding="utf-8")

print(f"✅ projects_aggregated gerado — {len(df_proj)} projetos")
print(df_proj[[c_project_id, "Horas_Orcadas", "Horas_Reais", "Criticidade"]].head())