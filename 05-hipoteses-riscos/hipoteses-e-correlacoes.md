# Hipóteses e correlações — mapa completo

**Objetivo:** listar tudo que saiu da EDA para priorização. Separa **fatos** (correlações observadas) de **hipóteses** (leituras possíveis). Sem decisão.

---

## Parte 1 — Correlações observadas (fatos)

Correlação = o que está nos dados. **Não implica causa.**

### C1. Segment ↔ survival
| Segment | Active share | Churn median (weeks) |
|---|---:|---:|
| Enterprise | 73.4% | 6 |
| Mid-Market | 38.3% | 2 |
| SMB | 24.7% | 1 |

### C2. `first_value_by_day7` ↔ survival (sinal mais forte)
| Segment | p(active \| FV=T) | p(active \| FV=F) | Δ |
|---|---:|---:|---:|
| Enterprise | 77.8% | 65.0% | +12.8 pp |
| Mid-Market | 46.9% | 29.7% | **+17.2 pp** |
| SMB | 32.2% | 16.7% | **+15.5 pp** |

Taxa atual de FV@D7: Enterprise 65%, MM 50%, SMB 51%.

### C3. `reported_quality_issue` ↔ survival (negativa)
| Segment | p(active \| QI=T) | p(active \| QI=F) | Δ |
|---|---:|---:|---:|
| Enterprise | 72.1% | 74.7% | −2.6 pp |
| Mid-Market | 34.3% | 41.0% | −6.7 pp |
| SMB | 18.8% | 26.9% | **−8.1 pp** |

Em MM/SMB, mesmo quem ativou (FV=T) tem survival menor se reportou quality issue (42.5% vs 34.9%).

### C4. `has_csm` ↔ survival (nula ou levemente negativa)
| Segment | p(active \| CSM=T) | p(active \| CSM=F) |
|---|---:|---:|
| Enterprise | 73.6% | 73.0% |
| Mid-Market | 36.5% | 39.3% |
| SMB | 21.4% | 25.0% |

### C5. `exec_sponsor` ↔ survival
| Segment | p(active \| sp=T) | p(active \| sp=F) | Δ |
|---|---:|---:|---:|
| Enterprise | 73.8% | 70.8% | +3.0 pp |
| Mid-Market | 56.1% | 35.9% | **+20.2 pp** |
| SMB | 35.5% | 23.4% | +12.1 pp |

**Mas:** n baixo (MM=41 seats sponsor, SMB=31). Em SMB, 0 contas têm sponsor+CSM simultâneo.

### C6. `uses_feature_x` ↔ survival (pequena)
| Segment | Δ pp |
|---|---:|
| Enterprise | +4.2 |
| Mid-Market | +8.1 |
| SMB | +9.3 |

### C7. `features_used_count` ↔ status (contagem de features usadas)
| Segment | active (média) | churned (média) |
|---|---:|---:|
| Enterprise | 5.83 | 5.06 |
| Mid-Market | 5.27 | 3.97 |
| SMB | 5.33 | 4.00 |

### C8. `avg_weekly_actions` ↔ status
Churned (todos os segmentos): 2.7–3.5 ações/sem históricas. Active: 15–17. **Não é uso leve, é colapso.**

### C9. Churn timing por segmento
Mediana de `weeks_active` até churn: SMB 1, MM 2, Enterprise 6. P75: SMB 3, MM 5, Enterprise 12.
Em SMB/MM a maioria morre **antes de w4**.

### C10. Funnel contracted → onboarded → active
| Segment | Contracted | Onboarded | Active | Leak total |
|---|---:|---:|---:|---:|
| Enterprise | 468 | 353 | 259 | 45% |
| Mid-Market | 453 | 350 | 134 | 70% |
| SMB | 381 | 296 | 73 | **81%** |

SMB vaza mais no **onboarding** (contracted→onboarded = 22% já perdido). MM/SMB vazam muito na **ativação**.

### C11. Cobertura de CSM por segmento
Enterprise 65% dos seats têm CSM; MM 36%; SMB 9%.

### C12. Cobertura de exec_sponsor
Enterprise 86% das contas têm sponsor; MM 13%; SMB 8%. Consistência accounts↔seats = 100%.

### C13. Padrões qualitativos consistentes com o quant
- **Cluster A** (blank canvas): INT-08/14/15/19 + CS notes 1066/1074/1086 + tickets de onboarding → casa com FV@D7 baixo em MM/SMB + mediana 1–2 sem.
- **Cluster B** (hallucination/trust): INT-03/06/07/16 + CS notes 1003/1053/1058 + 10 de 20 tickets `accuracy`/`wrong_answer`/`trust` → casa com `reported_quality_issue` negativo.
- **Cluster C** (expand): INT-01/04/05 + CS note 1006 + Feature Y (9 contas healthy) → explicitamente marcado "expansion lever, not churn driver".

### C14. Feature requests — contagem vs. intensidade
| Request | Contas | Perfil | Nota interna |
|---|---:|---|---|
| Bulk export | 14 | Todos segmentos | "Low intensity, no clear link to retention" |
| Source citations | 11 | MM+Ent, at_risk/churned | "Requested by accounts that churned or went internal-only" |
| Salesforce write-back | 9 | Ent healthy | **"NOT most requested, most VISIBLE. Expansion, not retention"** |
| Onboarding templates | 8 | SMB+MM low-activation | "Accounts that never reached first value" |
| Admin dashboard | 7 | Enterprise | "Supports expansion/renewal in big logos" |
| Weekly digest | 6 | All | "Mirrors what CSMs do manually" |
| Latency fix | 6 | Enterprise | "Concentrated in heavy document users" |
| Mobile | 5 | Mostly SMB | "Rarely used where shipped at peers" |

---

## Parte 2 — Hipóteses (leituras possíveis)

Cada hipótese: **O que afirma · Evidência a favor · Evidência contra · Alvo · Impacto · Esforço · Fit com 90 dias.**

### H1. Ativação guiada por persona (D0–D14) salva MM+SMB
**Afirma:** Levar o seat à "primeira tarefa relevante da função" em até 7 dias eleva FV@D7 → survival em MM/SMB.
- **A favor:** C2 (sinal mais forte), C9 (morte em 1–2 semanas), C13 Cluster A, feature request "Onboarding templates", funnel C10 vaza na ativação.
- **Contra:** Correlação ≠ causa. Pode haver confounders (persona já engajada ativa cedo). FV@D7 pode estar marcado por heurística enviesada.
- **Alvo:** MM+SMB, 646 seats atuais + coortes futuras.
- **Impacto:** Mover FV@D7 50% → 70% ≈ +3 pp survival em MM e SMB. ~20–32 seats salvos no pool atual.
- **Esforço:** Médio (gerar starter prompts por persona, scaffolding leve, usa IA). ~1 squad em 90 dias.
- **Fit 90 dias:** ✅ Alto. Leading indicator claro (FV@D7 rate).

### H2. Source-grounding + confidence reduz "trust collapse" (MM+Enterprise)
**Afirma:** Mostrar fonte/trecho exato e sinal de confiança por resposta reduz `reported_quality_issue` e protege survival de quem já ativou.
- **A favor:** C3 (quality issue negativo), C13 Cluster B, 11 contas pedindo citações, 10 de 20 tickets são accuracy/trust, CS note 1003 (marquee at_risk).
- **Contra:** Problema de foundation (retrieval, calibration) — meses, não 90 dias. Difícil "mostrar" o momento em que usuário sente diferença no protótipo. Não ataca o churn de 1–2 semanas de MM/SMB (esses nem chegaram a ter trust).
- **Alvo:** Enterprise (renewal protection) + MM at-risk que ativou.
- **Impacto:** Em MM+SMB, se zerado quality_issue, survival sobe 5–8 pp (teto hipotético).
- **Esforço:** Alto. Infra de retrieval/evaluation.
- **Fit 90 dias:** ⚠️ Baixo. Candidato a "guardrail" ou "constraint explícita", não aposta.

### H3. Digest de re-engagement produtizado reativa quem não formou hábito
**Afirma:** Email/in-app semanal com "valor da semana passada + 3 próximas coisas a tentar" reativa seats que caíram para uso baixo — replica o que CSM faz manual.
- **A favor:** INT-02/09/14/18 ("sem a CSM eu esqueceria"), CS team pede, feature request "Weekly digest" (6 contas), C4 (CSM não move stat porque cobertura é desigual — ao produtizar, cobre todos).
- **Contra:** Se seat nunca ativou, email não traz (C9 mostra morte em w1–w2). Pode ser **subcomponente da H1**, não aposta isolada.
- **Alvo:** MM principalmente; SMB com qualificação.
- **Impacto:** Difícil estimar sem baseline. Pode melhorar persistência a partir da w4.
- **Esforço:** Baixo-Médio.
- **Fit 90 dias:** ✅ Alto se combinado com H1.

### H4. Admin dashboard para o buyer reduz churn em Enterprise/MM
**Afirma:** Dashboard que o champion/sponsor usa para "provar ROI internamente" protege renewal.
- **A favor:** 7 feature requests (Enterprise), INT-04 ("basically sells the renewal"), nota interna "supports expansion/renewal in big logos".
- **Contra:** Enterprise já tem 73% survival. Esta é uma alavanca de **expansão/renewal**, não de retenção de seat. Pode ser parte de C/D strategy.
- **Alvo:** Enterprise sponsors + MM at-risk.
- **Impacto:** Não mensurável em survival direto; plausível em renewal rate.
- **Esforço:** Médio.
- **Fit 90 dias:** ⚠️ Médio. Métrica de outcome diferente da que o case pede (survival de seat).

### H5. Feature Y (Salesforce write-back) é expansão, não retenção
**Afirma:** Construir Feature Y amplia expansão em Enterprise healthy mas não move retenção.
- **A favor:** Nota interna explícita, requesters são healthy, Cluster C, INT-01/04 pedem para expandir.
- **Contra:** Bonito politicamente. Fundadores podem gostar.
- **Alvo:** Enterprise healthy.
- **Impacto em retenção:** Essencialmente zero.
- **Impacto em expansão:** Potencialmente alto (1006 e 1001 citam).
- **Fit 90 dias:** ❌ como aposta de retenção. ✅ como "NOT pursue" no doc.

### H6. Latency fix é problema real mas segmentado
**Afirma:** Melhorar latência em docs longos reduz abandono em Enterprise heavy users.
- **A favor:** TK-2007 (25–40s), 6 feature requests concentrados em Enterprise, INT-01 implícito.
- **Contra:** Enterprise não é o alvo de retenção. Problema localizado. Engenharia pesada, difícil quadrar com 90 dias de PM.
- **Fit 90 dias:** ❌ como aposta principal. ⚠️ como melhoria contínua.

### H7. Mobile app é falso sinal
**Afirma:** Pedido vem mas não é usado quando entregue (benchmark de peers).
- **A favor:** Nota interna direta, 5 contas, mostly SMB.
- **Fit:** ❌ Classic NOT pursue.

### H8. Bulk export é falso sinal de volume
**Afirma:** Mais pedida (14 contas) mas "low intensity", convenience ask sem link com retenção.
- **A favor:** Nota interna direta, pedido espalhado sem padrão de churn.
- **Fit:** ❌ Classic NOT pursue — útil para mostrar que você não confunde volume com importância.

### H9. CSM productization: substituir "ter CSM" pelo valor que CSM entrega
**Afirma:** CSM não move survival (C4) porque ter/não ter é binário barato — o que importa é a ação (check-in, nudge, recomendação). Produtizar essas ações funciona para todos.
- **A favor:** C4, C13 (interviews explicitamente dizem "o email da CSM é o que me traz de volta"), CS team pede digest.
- **Contra:** Risco de "humanizar fake" — se piora a experiência, aliena.
- **Overlap com H1 e H3:** grande. Pode ser a mesma coisa.
- **Fit 90 dias:** ✅ Médio-Alto se framing claro.

### H10. Exec sponsor é condição, não intervenção (mas é a maior Δ)
**Afirma:** Sponsors fecham loop de adoção organizacional. Em MM, +20 pp Δ survival.
- **A favor:** C5 em MM.
- **Contra:** n=4 contas em MM com sponsor. Sponsor é seleção (quem fecha sponsor já tende a ser conta engajada). Produto não "cria" sponsor — isso é sales.
- **Fit 90 dias:** ❌ não é intervenção de produto. Pode virar sinal de risco (contas sem sponsor merecem tratamento diferenciado).

### H11. SMB = self-serve puro ou nada
**Afirma:** CAC R$800, ARPU R$140/seat, 81% leak — qualquer solução com mão humana explode a economia. SMB precisa de ativação **100% automática** ou deve ser deprioritizada.
- **A favor:** Unit economics, C10, C11 (9% CSM em SMB).
- **Contra:** Dor altíssima; abandonar segmento é decisão GTM.
- **Implicação:** SMB entra na aposta de ativação **se** ela for produto puro.

### H12. "Buyer ≠ user" causa leak de contracted → onboarded
**Afirma:** Em SMB/MM, quem compra não convoca time — seats contratados morrem antes de logar.
- **A favor:** C10 (SMB 22% nunca onboarded; MM 23%), INT-10 ("couple used heavily, rest logged once"), CS 1071 (promo, nunca ativou).
- **Contra:** Pode ser falha de GTM, não de produto.
- **Fit 90 dias:** ⚠️ Mixed — superfície de ativação para buyer (convidar time guiado) resolve parte.

### H13. Enterprise tem curva estável porque tem exec_sponsor + CSM + comitê
**Afirma:** O "high retention" de Enterprise é consequência de GTM (sponsor+CSM+contrato grande), não do produto.
- **A favor:** C11+C12 (86% sponsor, 65% CSM).
- **Contra:** Não é testável com o pack. Hipótese explicativa.
- **Implicação:** Replicar o "efeito sponsor/CSM" via produto é a aposta subjacente de várias hipóteses.

---

## Parte 3 — Mapa de correlações cruzadas (interações)

- **FV@D7 × quality_issue (MM+SMB):** quem ativa + tem QI tem survival 34.9% vs quem ativa sem QI 42.5%. Qualidade **destrói valor recém-conquistado** → H1 sozinha pode não bastar se qualidade não melhora.
- **Sponsor × CSM:** em SMB 0 overlap; em Enterprise forte overlap. GTM diferente por segmento.
- **Segment × churn timing:** Enterprise morre tarde (trust/qualidade), MM/SMB cedo (ativação).
- **Onboarded seats × contracted (SMB):** 85/381 contracted viram ativos. Dois gaps em série (onboarding + ativação).

---

## Parte 4 — Framework de priorização

Para cada hipótese, 4 critérios:

| H | Impacto (seats/MRR) | Evidência | Esforço | Fit 90 dias | Fit "intervention, not foundation" |
|---|---|---|---|---|---|
| H1 Ativação guiada | **Alto** (646 seats + coortes) | **Forte** (C2, C9, C13-A) | Médio | ✅ | ✅ |
| H2 Source-grounding | Médio (renewal) | Forte (C3, C13-B) | Alto | ❌ | ❌ (foundation) |
| H3 Digest produtizado | Médio | Média (C13, qual) | Baixo | ✅ | ✅ |
| H4 Admin dashboard | Médio (renewal Ent) | Média | Médio | ⚠️ | ✅ |
| H5 Feature Y | Zero em retenção | — | — | ❌ | → NOT pursue |
| H6 Latency | Baixo (Ent niche) | Média | Alto | ❌ | ❌ |
| H7 Mobile | Zero | — | — | ❌ | → NOT pursue |
| H8 Bulk export | Zero | — | — | ❌ | → NOT pursue |
| H9 CSM productization | Alto (overlap H1+H3) | Forte | Médio | ✅ | ✅ |
| H10 Sponsor como sinal | — | Correlacional | — | GTM, não produto | — |
| H11 SMB = self-serve | Depende | Forte (unit econ) | — | Constraint, não aposta | — |
| H12 Buyer ≠ user | Médio | Média | Baixo | ⚠️ (subset H1) | ✅ |
| H13 Enterprise = GTM | Não testável | Hipótese | — | Framing | — |

---

## Parte 5 — O que você precisa decidir

1. **Qual pool atacar:** MM só, SMB só, ou MM+SMB? (H1/H3/H9 mudam de forma)
2. **Aposta "simples" (H1 pura, D0–D14) ou "ambiciosa" (H1+H3+H9 integradas em "activation + retention engine")?**
3. **H2 (trust) entra como:** aposta paralela, constraint no doc, ou NOT pursue explícito?
4. **NOT pursue:** H5 (Feature Y) é a decisão mais política — mantém?
5. **Impacto math se baseia em qual métrica:** FV@D7 rate (leading) ou direct cohort survival w12 (outcome)?

**Minha leitura (não decisão sua):** H1+H3+H9 em MM primeiro, SMB como extensão se der self-serve puro. H2 como guardrail. H5+H7+H8 como NOT pursue explícito.
