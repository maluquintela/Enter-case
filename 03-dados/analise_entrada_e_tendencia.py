"""
Análise reprodutível: entrada mensal de seats + tendência de retenção por coorte.

Fonte: 03-dados/shift-copilot-case-data.xlsx (não modificar).
Extração: 2026-05-31. Maio está quase completo (última onboarded_date observada: 2026-05-27).

Pré-requisitos:
    pip install pandas openpyxl

Uso:
    cd Enter-case
    python3 03-dados/analise_entrada_e_tendencia.py

Saídas:
    03-dados/saidas/*.csv
    03-dados/analise_entrada_e_tendencia.md
"""

from __future__ import annotations
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
XLSX = ROOT / "03-dados" / "shift-copilot-case-data.xlsx"
OUT_DIR = ROOT / "03-dados" / "saidas"
MD_PATH = ROOT / "03-dados" / "analise_entrada_e_tendencia.md"
OUT_DIR.mkdir(parents=True, exist_ok=True)

EXTRACT_DATE = pd.Timestamp("2026-05-31")

# -----------------------------------------------------------------------------
# Carregamento (header na linha 4 = header=3)
# -----------------------------------------------------------------------------
def load(sheet: str) -> pd.DataFrame:
    return pd.read_excel(XLSX, sheet_name=sheet, header=3)

seats = load("seats")
cohort = load("cohort_retention")
engagement = load("engagement_trends")

# -----------------------------------------------------------------------------
# Normalização de segment em `seats`
# -----------------------------------------------------------------------------
SEG_MAP = {
    "enterprise": "Enterprise",
    "ent": "Enterprise",
    "mid-market": "Mid-Market",
    "mid market": "Mid-Market",
    "mm": "Mid-Market",
    "smb": "SMB",
}

def normalize_segment(raw: str) -> str | None:
    if raw is None or (isinstance(raw, float) and pd.isna(raw)):
        return None
    key = str(raw).strip().lower()
    return SEG_MAP.get(key)

seats["segment_norm"] = seats["segment"].map(normalize_segment)

unmapped = seats[seats["segment_norm"].isna()]
assert len(unmapped) == 0, (
    f"Valores de segment não mapeados em seats: {seats.loc[unmapped.index, 'segment'].unique().tolist()}"
)

# Parse de datas
seats["onboarded_date"] = pd.to_datetime(seats["onboarded_date"])
seats["onboarded_month"] = seats["onboarded_date"].dt.to_period("M").astype(str)

# -----------------------------------------------------------------------------
# 1. Entrada de seats por segmento e mês de onboarding
# -----------------------------------------------------------------------------
entrada = (
    seats.groupby(["onboarded_month", "segment_norm"])
    .size()
    .unstack("segment_norm", fill_value=0)
    .reindex(columns=["Enterprise", "Mid-Market", "SMB"], fill_value=0)
    .sort_index()
)
entrada["Total"] = entrada.sum(axis=1)
entrada.index.name = "month"
entrada.to_csv(OUT_DIR / "01_entrada_seats_por_segmento_mes.csv")

# -----------------------------------------------------------------------------
# 2. Conferência cruzada com cohort_retention e engagement_trends
# -----------------------------------------------------------------------------
# cohort_retention: pegar cohort_size por (cohort_month, segment), ignorando "All"
cohort_clean = cohort[cohort["segment"] != "All"].copy()
cohort_pivot = (
    cohort_clean.pivot_table(
        index="cohort_month", columns="segment", values="cohort_size", aggfunc="sum"
    )
    .reindex(columns=["Enterprise", "Mid-Market", "SMB"], fill_value=0)
    .fillna(0)
    .astype(int)
    .sort_index()
)
cohort_pivot.index = cohort_pivot.index.astype(str)

# engagement_trends: new_seats_onboarded por mês (série total, sem segmento)
engagement = engagement.copy()
engagement["month"] = engagement["month"].astype(str)
eng_new = engagement.set_index("month")["new_seats_onboarded"].astype(int)

# Comparação por segmento
compare_seg = entrada[["Enterprise", "Mid-Market", "SMB"]].copy()
compare_seg.columns = [f"seats_{c}" for c in compare_seg.columns]
for c in ["Enterprise", "Mid-Market", "SMB"]:
    compare_seg[f"cohort_{c}"] = cohort_pivot[c]
    compare_seg[f"diff_{c}"] = compare_seg[f"seats_{c}"] - compare_seg[f"cohort_{c}"]
compare_seg = compare_seg.fillna(0).astype(int)
compare_seg.to_csv(OUT_DIR / "02a_conferencia_seats_vs_cohort.csv")

# Comparação com engagement_trends (total)
compare_total = pd.DataFrame({
    "seats_total": entrada["Total"],
    "engagement_new_seats": eng_new,
})
compare_total["diff"] = (
    compare_total["seats_total"].fillna(0) - compare_total["engagement_new_seats"].fillna(0)
)
compare_total = compare_total.fillna(0).astype(int)
compare_total.to_csv(OUT_DIR / "02b_conferencia_seats_vs_engagement.csv")

# Resumo booleano
all_match_cohort = (compare_seg[[f"diff_{c}" for c in ["Enterprise","Mid-Market","SMB"]]].abs().sum().sum() == 0)
all_match_eng = (compare_total["diff"].abs().sum() == 0)

# Divergências detalhadas
div_cohort = compare_seg[(compare_seg[[f"diff_{c}" for c in ["Enterprise","Mid-Market","SMB"]]].abs().sum(axis=1) > 0)]
div_eng = compare_total[compare_total["diff"] != 0]

# -----------------------------------------------------------------------------
# 3. Projeção (premissa, não dado): média mensal × 3
#    Janelas: últimos 2, 3, 6 meses e período todo.
#    Base: entrada observada em `seats` (fonte primária).
#    Maio-2026 incluído por estar quase completo (ver nota).
# -----------------------------------------------------------------------------
entrada_seg = entrada[["Enterprise", "Mid-Market", "SMB"]].copy()
meses_ordenados = entrada_seg.index.tolist()

def media_mensal(df: pd.DataFrame, n: int | None) -> pd.Series:
    if n is None:
        return df.mean(axis=0)
    return df.tail(n).mean(axis=0)

janelas = {
    "ultimos_2m": 2,
    "ultimos_3m": 3,
    "ultimos_6m": 6,
    "periodo_todo": None,
}
proj_rows = []
for nome, n in janelas.items():
    med = media_mensal(entrada_seg, n)
    proj_rows.append({
        "janela": nome,
        "n_meses": (n if n is not None else len(entrada_seg)),
        "media_mes_Enterprise": med["Enterprise"],
        "media_mes_Mid-Market": med["Mid-Market"],
        "media_mes_SMB": med["SMB"],
        "proj_90d_Enterprise": med["Enterprise"] * 3,
        "proj_90d_Mid-Market": med["Mid-Market"] * 3,
        "proj_90d_SMB": med["SMB"] * 3,
        "razao_MM_sobre_SMB": (med["Mid-Market"] / med["SMB"]) if med["SMB"] > 0 else float("inf"),
    })
proj = pd.DataFrame(proj_rows).set_index("janela")
proj.to_csv(OUT_DIR / "03_projecao_90d_premissa.csv")

# -----------------------------------------------------------------------------
# 4. Tendência da retenção por trimestre de coorte e segmento
#    Fonte: cohort_retention (ignorar "All"). Média ponderada por cohort_size.
#    Usar só coortes em que o horizonte foi observado (valor não vazio).
# -----------------------------------------------------------------------------
cohort_q = cohort_clean.copy()
cohort_q["cohort_month"] = cohort_q["cohort_month"].astype(str)
cohort_q["cohort_quarter"] = pd.PeriodIndex(cohort_q["cohort_month"], freq="M").to_timestamp().to_period("Q").astype(str)

HORIZONS = ["ret_w4", "ret_w8", "ret_w12"]

def weighted_retention(df: pd.DataFrame, horizon: str) -> tuple[float, int, int]:
    """Retorna (retencao_ponderada, n_seats_observados, n_coortes_observadas) ou (None,0,0)."""
    sub = df.dropna(subset=[horizon])
    if sub.empty or sub["cohort_size"].sum() == 0:
        return (None, 0, 0)
    weighted = (sub[horizon] * sub["cohort_size"]).sum() / sub["cohort_size"].sum()
    return (weighted, int(sub["cohort_size"].sum()), int(len(sub)))

retention_rows = []
for (seg, q), grp in cohort_q.groupby(["segment", "cohort_quarter"]):
    row = {"segment": seg, "cohort_quarter": q}
    for h in HORIZONS:
        ret, n_seats, n_coortes = weighted_retention(grp, h)
        row[h] = ret
        row[f"{h}_n_seats"] = n_seats
        row[f"{h}_n_coortes"] = n_coortes
    retention_rows.append(row)

retention_df = pd.DataFrame(retention_rows).sort_values(["segment", "cohort_quarter"])
retention_df.to_csv(OUT_DIR / "04_retencao_ponderada_por_trimestre.csv", index=False)

# -----------------------------------------------------------------------------
# 5. Totais de seats por segmento (onboarded, ativos, perdidos, % ativos)
# -----------------------------------------------------------------------------
totais = (
    seats.groupby("segment_norm")
    .agg(
        onboarded=("seat_id", "count"),
        ativos=("status", lambda s: (s == "active").sum()),
    )
    .reindex(["Enterprise", "Mid-Market", "SMB"])
)
totais["perdidos"] = totais["onboarded"] - totais["ativos"]
totais["pct_ativos"] = (totais["ativos"] / totais["onboarded"]) * 100
totais.index.name = "segment"
totais.to_csv(OUT_DIR / "05_totais_por_segmento.csv")

# -----------------------------------------------------------------------------
# Impressão formatada
# -----------------------------------------------------------------------------
pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 30)
pd.set_option("display.max_rows", 50)

def fmt(df: pd.DataFrame) -> pd.DataFrame:
    return df.round(1)

print("=" * 80)
print("DADOS")
print("=" * 80)

print("\n[1] Entrada de seats por segmento e mês (onboarded_date, fonte: aba seats)")
print(entrada.to_string())

print("\n[2a] Conferência: seats vs cohort_retention.cohort_size (por segmento e mês)")
print(compare_seg.to_string())
print(f"\n   → Todos os meses batem? {all_match_cohort}")
if not all_match_cohort:
    print("   → Divergências:")
    print(div_cohort.to_string())

print("\n[2b] Conferência: total seats vs engagement_trends.new_seats_onboarded")
print(compare_total.to_string())
print(f"\n   → Todos os meses batem? {all_match_eng}")
if not all_match_eng:
    print("   → Divergências:")
    print(div_eng.to_string())

print("\n[4] Retenção ponderada por cohort_size, por trimestre e segmento")
print("    (usando só coortes com horizonte observado)")
print(fmt(retention_df.set_index(["segment","cohort_quarter"])).to_string())

print("\n[5] Totais de seats por segmento")
print(fmt(totais).to_string())

print("\n" + "=" * 80)
print("PROJEÇÃO (premissa — supõe que o ritmo recente se mantém)")
print("=" * 80)
print("\n[3] Projeção de entrada em 90 dias = média mensal × 3")
print(fmt(proj).to_string())

# -----------------------------------------------------------------------------
# Resumo em Markdown
# -----------------------------------------------------------------------------
def df_to_md(df: pd.DataFrame, round_=1) -> str:
    return df.round(round_).to_markdown()

md_parts = []
md_parts.append("# Análise de entrada de seats e tendência de retenção\n")
md_parts.append("Script: `03-dados/analise_entrada_e_tendencia.py`")
md_parts.append("Fonte: `03-dados/shift-copilot-case-data.xlsx` · extração 2026-05-31\n")
md_parts.append("---")
md_parts.append("\n## Premissas e normalizações\n")
md_parts.append("- Cabeçalho em todas as abas lido com `header=3` (linha 4).")
md_parts.append("- `segment` em `seats` normalizado via `strip().lower()` + mapa para 3 valores canônicos (Enterprise, Mid-Market, SMB). Nenhuma linha ficou sem segmento.")
md_parts.append('- "active" = `status == "active"` (conforme read_me: usou nas ~3 semanas antes de 2026-05-31).')
md_parts.append("- Extração 2026-05-31; maio-2026 está **quase completo** (última `onboarded_date` observada: 2026-05-27). Inclui-se maio nas médias — ver caveat no item 3.")
md_parts.append("- Projeção de 90 dias = média mensal × 3. Não é previsão; é **premissa** baseada no ritmo recente.\n")

md_parts.append("---")
md_parts.append("\n## DADOS\n")

md_parts.append("### 1. Entrada de seats por segmento e mês (fonte: aba `seats`)\n")
md_parts.append(df_to_md(entrada, 0))

md_parts.append("\n### 2a. Conferência: `seats` vs `cohort_retention.cohort_size`\n")
md_parts.append(f"Todos os meses batem em todos os segmentos: **{all_match_cohort}**.")
if not all_match_cohort:
    md_parts.append("\nDivergências:\n")
    md_parts.append(df_to_md(div_cohort, 0))
md_parts.append("\n### 2b. Conferência: total `seats` vs `engagement_trends.new_seats_onboarded`\n")
md_parts.append(f"Todos os meses batem: **{all_match_eng}**.")
if not all_match_eng:
    md_parts.append("\nDivergências:\n")
    md_parts.append(df_to_md(div_eng, 0))

md_parts.append("\n### 4. Retenção ponderada (cohort_size) por trimestre e segmento\n")
md_parts.append("Usa só coortes em que o horizonte foi observado (valor não vazio). `n_seats` é o total ponderado disponível na célula; `n_coortes` é quantas coortes-mês entraram.\n")
md_parts.append(df_to_md(retention_df.set_index(["segment","cohort_quarter"]), 3))

md_parts.append("\n### 5. Totais por segmento (`seats`)\n")
md_parts.append(df_to_md(totais, 1))

md_parts.append("\n---")
md_parts.append("\n## PROJEÇÃO (premissa — supõe que o ritmo recente se mantém)\n")
md_parts.append("### 3. Entrada estimada em 90 dias\n")
md_parts.append("`proj_90d = media_mensal × 3`. `razao_MM_sobre_SMB` é a média mensal de Mid-Market dividida pela de SMB em cada janela.\n")
md_parts.append(df_to_md(proj, 2))

md_parts.append("\n---")
md_parts.append("\n## Limites explícitos\n")
md_parts.append("- **Maio-2026 está quase completo, não completo** (corte em 2026-05-31, última onboarded_date 2026-05-27). Pode subestimar ligeiramente a entrada de maio e, por tabela, puxar levemente para baixo as janelas que o incluem.")
md_parts.append("- **Amostras pequenas**: em várias células de retenção o `n_seats` disponível é baixo (ver coluna `*_n_seats`). Trimestres sem Enterprise (anteriores a 2025-Q2) refletem ausência do segmento no dataset nessas datas.")
md_parts.append("- **Tendência de retenção é por coorte** (mês/trimestre de onboarding) × horizonte. Horizontes mais longos (w12) só existem para coortes com ≥12 semanas desde o onboarding — coortes recentes ficam truncadas.")
md_parts.append("- **Projeção ≠ dado**. A premissa 'ritmo recente se mantém' pode falhar por GTM, sazonalidade, ou mudança de preço/segmento.")
md_parts.append("- **Não foi feita** nenhuma leitura de negócio, escolha de segmento, aposta ou priorização. Só descrição numérica.\n")

MD_PATH.write_text("\n".join(md_parts), encoding="utf-8")
print(f"\nResumo salvo em: {MD_PATH.relative_to(ROOT)}")
print(f"CSVs salvos em:  {OUT_DIR.relative_to(ROOT)}/")
