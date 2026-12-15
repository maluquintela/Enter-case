# Análise de entrada de seats e tendência de retenção

Script: `03-dados/analise_entrada_e_tendencia.py`
Fonte: `03-dados/shift-copilot-case-data.xlsx` · extração 2026-05-31

---

## Premissas e normalizações

- Cabeçalho em todas as abas lido com `header=3` (linha 4).
- `segment` em `seats` normalizado via `strip().lower()` + mapa para 3 valores canônicos (Enterprise, Mid-Market, SMB). Nenhuma linha ficou sem segmento.
- "active" = `status == "active"` (conforme read_me: usou nas ~3 semanas antes de 2026-05-31).
- Extração 2026-05-31; maio-2026 está **quase completo** (última `onboarded_date` observada: 2026-05-27). Inclui-se maio nas médias — ver caveat no item 3.
- Projeção de 90 dias = média mensal × 3. Não é previsão; é **premissa** baseada no ritmo recente.

---

## DADOS

### 1. Entrada de seats por segmento e mês (fonte: aba `seats`)

| month   |   Enterprise |   Mid-Market |   SMB |   Total |
|:--------|-------------:|-------------:|------:|--------:|
| 2025-01 |            0 |            0 |    16 |      16 |
| 2025-02 |            0 |           13 |    24 |      37 |
| 2025-03 |            0 |           10 |    35 |      45 |
| 2025-04 |            0 |           14 |    29 |      43 |
| 2025-05 |           13 |           19 |    29 |      61 |
| 2025-06 |           16 |           21 |    23 |      60 |
| 2025-07 |           18 |           46 |    14 |      78 |
| 2025-08 |           20 |           38 |    25 |      83 |
| 2025-09 |           39 |           17 |    22 |      78 |
| 2025-10 |           28 |           22 |    15 |      65 |
| 2025-11 |           20 |           21 |     9 |      50 |
| 2025-12 |           24 |           17 |    14 |      55 |
| 2026-01 |           34 |           19 |    11 |      64 |
| 2026-02 |           22 |           20 |    13 |      55 |
| 2026-03 |           25 |           26 |     8 |      59 |
| 2026-04 |           29 |           23 |     5 |      57 |
| 2026-05 |           65 |           24 |     4 |      93 |

### 2a. Conferência: `seats` vs `cohort_retention.cohort_size`

Todos os meses batem em todos os segmentos: **True**.

### 2b. Conferência: total `seats` vs `engagement_trends.new_seats_onboarded`

Todos os meses batem: **True**.

### 4. Retenção ponderada (cohort_size) por trimestre e segmento

Usa só coortes em que o horizonte foi observado (valor não vazio). `n_seats` é o total ponderado disponível na célula; `n_coortes` é quantas coortes-mês entraram.

|                          |   ret_w4 |   ret_w4_n_seats |   ret_w4_n_coortes |   ret_w8 |   ret_w8_n_seats |   ret_w8_n_coortes |   ret_w12 |   ret_w12_n_seats |   ret_w12_n_coortes |
|:-------------------------|---------:|-----------------:|-------------------:|---------:|-----------------:|-------------------:|----------:|------------------:|--------------------:|
| ('Enterprise', '2025Q2') |    0.828 |               29 |                  2 |    0.69  |               29 |                  2 |     0.586 |                29 |                   2 |
| ('Enterprise', '2025Q3') |    0.909 |               77 |                  3 |    0.883 |               77 |                  3 |     0.844 |                77 |                   3 |
| ('Enterprise', '2025Q4') |    0.958 |               72 |                  3 |    0.847 |               72 |                  3 |     0.819 |                72 |                   3 |
| ('Enterprise', '2026Q1') |    0.864 |               81 |                  3 |    0.63  |               81 |                  3 |     0.607 |                56 |                   2 |
| ('Enterprise', '2026Q2') |    0.931 |               29 |                  1 |  nan     |                0 |                  0 |   nan     |                 0 |                   0 |
| ('Mid-Market', '2025Q1') |    0.696 |               23 |                  2 |    0.565 |               23 |                  2 |     0.565 |                23 |                   2 |
| ('Mid-Market', '2025Q2') |    0.5   |               54 |                  3 |    0.37  |               54 |                  3 |     0.352 |                54 |                   3 |
| ('Mid-Market', '2025Q3') |    0.456 |              101 |                  3 |    0.317 |              101 |                  3 |     0.297 |               101 |                   3 |
| ('Mid-Market', '2025Q4') |    0.5   |               60 |                  3 |    0.367 |               60 |                  3 |     0.35  |                60 |                   3 |
| ('Mid-Market', '2026Q1') |    0.662 |               65 |                  3 |    0.415 |               65 |                  3 |     0.282 |                39 |                   2 |
| ('Mid-Market', '2026Q2') |    0.739 |               23 |                  1 |  nan     |                0 |                  0 |   nan     |                 0 |                   0 |
| ('SMB', '2025Q1')        |    0.414 |               75 |                  3 |    0.333 |               75 |                  3 |     0.333 |                75 |                   3 |
| ('SMB', '2025Q2')        |    0.407 |               81 |                  3 |    0.284 |               81 |                  3 |     0.272 |                81 |                   3 |
| ('SMB', '2025Q3')        |    0.279 |               61 |                  3 |    0.23  |               61 |                  3 |     0.23  |                61 |                   3 |
| ('SMB', '2025Q4')        |    0.29  |               38 |                  3 |    0.21  |               38 |                  3 |     0.184 |                38 |                   3 |
| ('SMB', '2026Q1')        |    0.313 |               32 |                  3 |    0.25  |               32 |                  3 |     0.292 |                24 |                   2 |
| ('SMB', '2026Q2')        |    0.8   |                5 |                  1 |  nan     |                0 |                  0 |   nan     |                 0 |                   0 |

### 5. Totais por segmento (`seats`)

| segment    |   onboarded |   ativos |   perdidos |   pct_ativos |
|:-----------|------------:|---------:|-----------:|-------------:|
| Enterprise |         353 |      259 |         94 |         73.4 |
| Mid-Market |         350 |      134 |        216 |         38.3 |
| SMB        |         296 |       73 |        223 |         24.7 |

---

## PROJEÇÃO (premissa — supõe que o ritmo recente se mantém)

### 3. Entrada estimada em 90 dias

`proj_90d = media_mensal × 3`. `razao_MM_sobre_SMB` é a média mensal de Mid-Market dividida pela de SMB em cada janela.

| janela       |   n_meses |   media_mes_Enterprise |   media_mes_Mid-Market |   media_mes_SMB |   proj_90d_Enterprise |   proj_90d_Mid-Market |   proj_90d_SMB |   razao_MM_sobre_SMB |
|:-------------|----------:|-----------------------:|-----------------------:|----------------:|----------------------:|----------------------:|---------------:|---------------------:|
| ultimos_2m   |         2 |                  47    |                  23.5  |            4.5  |                141    |                 70.5  |          13.5  |                 5.22 |
| ultimos_3m   |         3 |                  39.67 |                  24.33 |            5.67 |                119    |                 73    |          17    |                 4.29 |
| ultimos_6m   |         6 |                  33.17 |                  21.5  |            9.17 |                 99.5  |                 64.5  |          27.5  |                 2.35 |
| periodo_todo |        17 |                  20.76 |                  20.59 |           17.41 |                 62.29 |                 61.76 |          52.24 |                 1.18 |

---

## Limites explícitos

- **Maio-2026 está quase completo, não completo** (corte em 2026-05-31, última onboarded_date 2026-05-27). Pode subestimar ligeiramente a entrada de maio e, por tabela, puxar levemente para baixo as janelas que o incluem.
- **Amostras pequenas**: em várias células de retenção o `n_seats` disponível é baixo (ver coluna `*_n_seats`). Trimestres sem Enterprise (anteriores a 2025-Q2) refletem ausência do segmento no dataset nessas datas.
- **Tendência de retenção é por coorte** (mês/trimestre de onboarding) × horizonte. Horizontes mais longos (w12) só existem para coortes com ≥12 semanas desde o onboarding — coortes recentes ficam truncadas.
- **Projeção ≠ dado**. A premissa 'ritmo recente se mantém' pode falhar por GTM, sazonalidade, ou mudança de preço/segmento.
- **Não foi feita** nenhuma leitura de negócio, escolha de segmento, aposta ou priorização. Só descrição numérica.
