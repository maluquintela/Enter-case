# EDA inicial — Shift Copilot data pack

**Fonte:** `03-dados/shift-copilot-case-data.xlsx` · extraído em 2026-05-31.
**Objetivo:** mapear onde está a alavanca de retenção. Não escolhe aposta — informa a decisão.

---

## 0. Qualidade dos dados — o que confiar

| Aba | Linhas | Confiança | Notas |
|---|---|---|---|
| `accounts` | 116 logos | Alta (schema limpo) | Bool flags OK. `account_status` aplicado "inconsistentemente no passado" (caveat do read_me) — usar como sinal direcional. |
| `seats` | 999 seats | Alta para booleans; **média para `segment`** | Segment vem sujo: `ENT`, `MM`, `SMB `, `Smb`, `enterprise`, `Mid Market` — **normalizei** para 3 segments. 23 nulos em `last_active_date` (todos ativos recentes — não bloqueia). |
| `cohort_retention` | 64 linhas (cohort×segmento) | Média | Pré-agregado por analista que saiu, "não re-validado". Blanks = horizonte ainda não observável. Coortes 2025-01 a 2025-04 sem Enterprise (Enterprise só entra 2025-05) — provável mudança de GTM. |
| `engagement_trends` | 17 meses | Média | `total_actions_est` é estimativa (avg_weekly × 4.3). Direcional. |
| `support_tickets` | 20 tickets | Baixa (amostra, 3 meses) | Categoria hand-typed. **Não é export completo** — não usar para base rate; usar para cores de dor. |
| `cs_churn_notes` | 12 notas | Baixa (subjetivo, amostra) | Ótimo para triangular com dados quantitativos. |
| `user_interviews` | 20 entrevistas | Baixa como base rate (**não aleatório**) | Ricas para padrões. Cruzar com status da conta para checar se dizem ≠ do que fazem. |
| `feature_requests` | 8 pedidos | Média | Contagens aproximadas, double-counting possível. O `internal_note` já traz leitura editorializada. |
| `unit_economics` | Métricas-chave | Alta | Benchmarks "estimativas internas". Preço por seat/segmento, ARPU R$207, GM 72%, CAC assimétrico. |

**Caveats estruturais:**
- "Seat survival rate — mature ≥12mo = 29.2%" (unit econ) ≠ NRR. Não inclui expansão.
- Billed MRR permanece contratado até renovação — **leak de uso aparece na receita só no renewal**. Receita é indicador atrasado.

---

## 1. Onde está a retenção hoje — por segmento

### Seat survival (active share no extract)
| Segment | Seats onboarded | Active share | Pool ativo | MRR atual (R$) |
|---|---:|---:|---:|---:|
| **Enterprise** | 353 | **73.4%** | 259 | 103.920 |
| **Mid-Market** | 350 | **38.3%** | 134 | 64.980 |
| **SMB** | 296 | **24.7%** | 73 | 30.240 |

### Cohort retention (ret_w12, blended "All" por mês de onboarding)
- 2025-H1 (pré-Enterprise): **23–49%** @ w12 — segmento puxado por SMB/MM.
- 2025-H2 (com Enterprise): **37–56%** @ w12 — Enterprise entra e eleva o blend.
- **Enterprise isolado: 56–90% @ w12** — curva estável e alta.
- **Mid-Market: 24–59% @ w12** — volátil, deteriora em algumas coortes (2025-04, 2025-10, 2025-11).
- **SMB: 13–38% @ w12** — teto baixo em todas as coortes.

### Account health
| Segment | Healthy | At risk | Churned |
|---|---:|---:|---:|
| Enterprise (14) | 14 | 0 | 0 |
| Mid-Market (30) | 13 | 16 | 1 |
| SMB (72) | 17 | 38 | 17 |

**Leitura:** Enterprise não tem problema de retenção — é alavanca de **expansão**. A sangria está em **MM e SMB**, com dois perfis diferentes.

---

## 2. Qual pool importa mais (peso × dor)

| Segment | Logos | MRR contratado | MRR atual | Gap (leak) | Dor (1–active_share) |
|---|---:|---:|---:|---:|---:|
| Enterprise | 14 | 112.320 | 103.920 | 8% | 27% |
| Mid-Market | 30 | 81.540 | 64.980 | 20% | 62% |
| SMB | 72 | 53.340 | 30.240 | **43%** | 75% |

**Peso × dor:**
- **Mid-Market:** MRR relevante (33% do total) + dor alta + 16 contas at_risk (dinheiro sob ameaça no próximo renewal).
- **SMB:** 72 logos (62% dos logos) mas MRR baixo (15%). Dor altíssima, CAC baixo (R$800) — economia só fecha se for self-serve escalável.
- **Enterprise:** pouca dor, MRR alto por logo. Oportunidade de expansão (Feature Y), não retenção.

---

## 3. Sinais correlacionados com survival

### `first_value_by_day7` — o sinal mais forte

| Segment | p(active \| FV@D7=True) | p(active \| FV@D7=False) | Δ |
|---|---:|---:|---:|
| Enterprise | 77.8% | 65.0% | +12.8 pp |
| Mid-Market | 46.9% | 29.7% | **+17.2 pp** |
| SMB | 32.2% | 16.7% | **+15.5 pp** |

**FV@D7 rate hoje:** Enterprise 65%, MM 50%, SMB 51%. Headroom claro em MM/SMB.

### `has_csm` — fraco onde não há cobertura, nulo onde há
- Enterprise: 65% dos seats têm CSM → survival idêntico com/sem (não é diferenciador no segmento).
- Mid-Market: 36% têm CSM → survival **igual** (36.5% vs 39.3%). CSM não está salvando MM.
- SMB: 9% têm CSM → survival igual.

### `exec_sponsor`
- Mid-Market: **+20 pp de survival com sponsor** (56% vs 36%). Mas só 12% dos seats têm.
- SMB: +12 pp. Enterprise: ~zero (quase todos têm).

### `uses_feature_x`
- MM: +8 pp. SMB: +9 pp. Pequeno; não discrimina forte.

### `reported_quality_issue`
- Enterprise: −2.6 pp (toleram). MM: −6.7 pp. SMB: **−8.1 pp**.
- Overlap crítico em MM+SMB: `FV@D7=True & quality_issue=True` → survival **34.9%** vs `FV@D7=True & quality_issue=False` → **42.5%**. Qualidade **destrói valor recém-conquistado**.

### Churn timing (weeks_active para churned)
| Segment | Mediana | p75 |
|---|---:|---:|
| Enterprise | 6 sem | 12 sem |
| Mid-Market | **2 sem** | 5 sem |
| SMB | **1 sem** | 3 sem |

**MM e SMB morrem muito cedo** — a maioria antes de virar hábito. Enterprise que morre, morre tarde (diferente perfil de problema).

### Engagement no churn
Churned (todos segmentos): ~2.7–3.5 ações/semana histórico vs. ativos ~15–17. Churn não é "uso leve" — é **colapso**.

---

## 4. Impact math — simulação (survival ↑ se FV@D7 ↑)

Se mantivermos p(active|FV) e p(active|~FV) constantes e só movermos a **taxa de FV@D7**:

| Segment | Cur FV | Cur survival | FV→70% | FV→80% |
|---|---:|---:|---:|---:|
| Mid-Market | 50% | 38.3% | **41.7%** (+3.4 pp) | 43.4% (+5.1 pp) |
| SMB | 51% | 24.7% | **27.6%** (+2.9 pp) | 29.1% (+4.4 pp) |

Em MM+SMB (646 seats): ganhar 3–5 pp de survival ≈ **20–32 seats salvos** só no pool atual, ~R$3.6k–5.8k MRR recorrente (preços 180/140). Multiplicar por coortes futuras amplifica.

**Alavanca secundária:** sumir com `reported_quality_issue=True` em MM+SMB (34% dos seats). Se zerado (hipotético), survival em MM+SMB sobe ~5–8 pp adicionais.

---

## 5. Triangulação qualitativa — 3 clusters consistentes

### Cluster A — "Blank canvas / no first value" (MM + SMB)
- **CS notes:** 1066, 1080, 1074, 1086, 1071 → "never reached first value", "never figured out", "logged in once, gone".
- **Interviews:** INT-08, INT-14, INT-15, INT-19 → "blank box", "stared at empty box", "no hand-holding", "never got going".
- **Tickets:** TK-2034, TK-2019 (onboarding), TK-1949 (starter prompts), TK-1985 ("forgot it existed").
- **Feature request:** "Onboarding starter prompts/templates by role" (8 contas, SMB+MM baixa ativação) + "Weekly value digest / re-engagement email" (6 contas, mirror do que CSM faz manual).
- **Match com quant:** FV@D7 50–51% em MM/SMB, mediana 1–2 semanas até churn, has_csm irrelevante onde não existe cobertura.

### Cluster B — "Trust broken by hallucination" (MM + Enterprise)
- **CS notes:** 1003 ("marquee, fabricated clause, renewal at risk"), 1053, 1052, 1058 — "lost trust after wrong figure".
- **Interviews:** INT-03, INT-06, INT-07, INT-16 — "trust took a real hit", "never fully trusted", "stopped using for client-facing".
- **Tickets:** 10 tickets de accuracy/wrong answer/trust (metade dos 20) — **High priority** em quase todos.
- **Feature request:** "Source citations / confidence on every answer" (11 contas, MM+Enterprise, several at-risk/churned).
- **Match com quant:** quality_issue reduz survival em MM/SMB; em Enterprise é churn risk em logos grandes (1003 marquee).

### Cluster C — "Happy & expanding" (Enterprise)
- **Interviews:** INT-01, INT-04, INT-05, INT-12 — "I'd expand", "it works", "wishlist is integrations".
- **CS notes:** 1006 "heavy happy users, Feature Y ask — expansion lever, not churn driver".
- **Feature request:** "Salesforce write-back (Feature Y)" — 9 contas, **mostly healthy/expanding Enterprise**. Internal note: "the most VISIBLE ask — but requesters are among our HEALTHIEST accounts; tied to expansion, not retention."
- **Risk to flag:** Feature Y é o pedido mais sedutor e **não resolve retenção**. Guardrail explícito no doc.

### Ruídos / asks a deprioritizar
- **Bulk export (14 contas, highest count):** "convenience ask with no clear link to retention" (internal_note). Typical false signal if você for por volume.
- **Mobile app (5 contas):** "rarely used where shipped at peers". Typical vaidade de SMB.

---

## 6. Hipóteses que saem da EDA (para a decisão da aposta)

1. **H1 (forte):** Ativação assistida (first value guiado por persona/segmento) em MM+SMB é a aposta de maior impacto/esforço. Ataca Cluster A, movimenta FV@D7 que é o sinal mais forte, tem leading indicator claro, cabe em 90 dias.
2. **H2 (forte):** Source-grounding + confidence signals é condição necessária para reter Enterprise/MM que já ativaram — mas grande demais para 90 dias e tecnicamente longe (retrieval, calibration). Mais "foundations" que "intervention".
3. **H3 (média):** Pipeline de re-engagement automático (digest "produtizado" do que CSM faz manual) ataca Cluster A e D (MM que forma hábito frágil). Pode ser parte da H1.
4. **H4 (descartar como aposta principal):** Feature Y, bulk export, mobile. Ótimos sinais de que não é onde está a retenção.

---

## 7. Lacunas e premissas a declarar

- **Segmento de "activation":** não há evento explícito "activated" vs. "first value". Usar `first_value_by_day7` como proxy.
- **"Active" = usou nas últimas ~3 semanas antes de 2026-05-31** (read_me). Não é "activo nesta semana". Trabalhar com essa definição.
- **Coortes recentes (2026-03 em diante)** não têm w24 e algumas não têm w12 — impact math de 90 dias precisa trabalhar com w4 e w8 como proxy.
- **NRR não é informável** com o pack atual — modelo de impacto fica em survival × ARPU.
- **Preços e CAC assimétricos:** SMB CAC R$800, MM R$6k, Enterprise R$45k. Qualquer intervenção que precise de "mão humana" quebra economia em SMB.

---

## 8. Observações para a Etapa P2 (ponto de partida pra decisão)

1. O quadrante a atacar é **MM + SMB, janela D0–D14 de onboarding**. Aí estão o volume, a dor, o sinal mais forte, e o churn-timing que sangra antes de virar hábito.
2. **Enterprise não é retenção** — e isso é a parte difícil do "NOT pursue" (Feature Y é tentador).
3. **Qualidade/trust é problema real** mas é reforma de foundation; propor como guardrail/constraint, não aposta.
4. A aposta provavelmente é **"activation produtizada por persona"** (onboarding guiado + nudges automáticos) — mas essa é **decisão sua**, não minha.
