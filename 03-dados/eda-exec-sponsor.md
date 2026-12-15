# EDA — `exec_sponsor` por segmento

**Fonte:** `03-dados/shift-copilot-case-data.xlsx` · abas `accounts`, `seats`, `read_me`.
**Escopo:** distribuição de `exec_sponsor` por segmento, consistência entre abas e cruzamento com `has_csm`. **Sem leitura causal.**

---

## Premissas e normalizações aplicadas

1. **Segment em `accounts`** vem limpo (apenas `Enterprise`, `Mid-Market`, `SMB`). **Não normalizei.**
2. **Segment em `seats`** veio com 6 variantes (`ENT`, `enterprise`, `MM`, `Mid Market`, `SMB `, `Smb`). Mapeei para 3 canônicos. 16 seats afetados (1.6%).
3. `exec_sponsor` é **boolean** em ambas as abas; não há nulos. Não houve conversão de tipo.
4. Para "tamanho de conta" usei **`contracted_seats`** e **`mrr_contracted`** (não `active_seats`/`mrr_current`), porque sponsor é uma condição do contrato, não do uso atual.
5. Para "consistência entre abas" assumi que o `exec_sponsor` de um seat **deveria igualar** o `exec_sponsor` da conta a que ele pertence (via `account_id`). Esta é uma premissa de modelo — não está documentada no `read_me`.
6. **Não ponderei** médias de seats pelo tamanho da conta — contagens de seats refletem acumulação natural (contas grandes pesam mais).
7. `read_me` da aba `accounts`: *"quality_incidents = count of seats on the account that logged a quality complaint. Status thresholds are our CS team's rough rule of thumb, applied inconsistently in the past."* — nada afeta `exec_sponsor`.
8. `read_me` da aba `seats`: *"Some fields blank where the system didn't log them."* — `exec_sponsor` não tem nulos neste pack.

---

## 1. Contas com `exec_sponsor` por segmento

| Segment | Nº contas | Com sponsor | % contas |
|---|---:|---:|---:|
| Enterprise | 14 | 12 | **85.7%** |
| Mid-Market | 30 | 4 | 13.3% |
| SMB | 72 | 6 | 8.3% |
| **Total** | **116** | **22** | **19.0%** |

## 2. Seats em contas com `exec_sponsor` por segmento

| Segment | Nº seats | Seats com sponsor | % seats |
|---|---:|---:|---:|
| Enterprise | 353 | 305 | **86.4%** |
| Mid-Market | 350 | 41 | 11.7% |
| SMB | 296 | 31 | 10.5% |
| **Total** | **999** | **377** | **37.7%** |

**Nota:** `% seats` ≈ `% contas` dentro de cada segmento, confirmando que o atributo é consistente a nível de conta (ver §4). O total de seats com sponsor (37.7%) é maior que o total de contas com sponsor (19.0%) porque contas Enterprise com sponsor têm muitos seats cada.

---

## 3. Tamanho das contas: com sponsor vs. sem sponsor (dentro do segmento)

Todas as medianas em `contracted_seats` e `mrr_contracted`.

| Segment | Grupo | n | Mediana contracted_seats | Mediana MRR (R$) |
|---|---|---:|---:|---:|
| Enterprise | **Com sponsor** | 12 | 37.5 | 9.000 |
| Enterprise | Sem sponsor | 2 | 34.0 | 8.160 |
| Enterprise | *Segmento (todos)* | 14 | *37.5* | *9.000* |
| Mid-Market | **Com sponsor** | 4 | 12.5 | 2.250 |
| Mid-Market | Sem sponsor | 26 | 16.5 | 2.970 |
| Mid-Market | *Segmento (todos)* | 30 | *16.0* | *2.880* |
| SMB | **Com sponsor** | 6 | 6.0 | 840 |
| SMB | Sem sponsor | 66 | 5.0 | 700 |
| SMB | *Segmento (todos)* | 72 | *5.0* | *700* |

**Observações factuais:**
- Enterprise: contas com sponsor têm **tamanho mediano igual ou ligeiramente maior** que as sem (n=2 sem sponsor; amostra mínima).
- Mid-Market: contas com sponsor têm **mediana ligeiramente menor** (12.5 vs 16.5 seats; R$2.250 vs R$2.970).
- SMB: contas com sponsor têm **mediana ligeiramente maior** (6 vs 5 seats; R$840 vs R$700).
- **Nenhuma das diferenças é grande o suficiente para afirmar que "sponsor = conta maior" dentro do segmento** — amostras pequenas, especialmente em Mid-Market (n=4) e SMB (n=6).

---

## 4. Consistência entre `accounts` e `seats`

Comparei, para cada seat, se `seats.exec_sponsor` == `accounts.exec_sponsor` (via `account_id`).

| Segment | Nº seats | Inconsistentes | % inconsistentes |
|---|---:|---:|---:|
| Enterprise | 353 | 0 | 0.0% |
| Mid-Market | 350 | 0 | 0.0% |
| SMB | 296 | 0 | 0.0% |
| **Total** | **999** | **0** | **0.0%** |

**Observação:** `exec_sponsor` é **perfeitamente consistente** entre `seats` e `accounts` em todos os registros. Pode ser tratado como atributo de nível de conta propagado para seats.

---

## 5. Cruzamento `exec_sponsor` × `has_csm`

### Contas

#### Enterprise (n=14)

| | has_csm=False | has_csm=True | Total |
|---|---:|---:|---:|
| exec_sponsor=False | 2 | 0 | 2 |
| exec_sponsor=True | 3 | 9 | 12 |
| **Total** | **5** | **9** | **14** |

#### Mid-Market (n=30)

| | has_csm=False | has_csm=True | Total |
|---|---:|---:|---:|
| exec_sponsor=False | 16 | 10 | 26 |
| exec_sponsor=True | 2 | 2 | 4 |
| **Total** | **18** | **12** | **30** |

#### SMB (n=72)

| | has_csm=False | has_csm=True | Total |
|---|---:|---:|---:|
| exec_sponsor=False | 59 | 7 | 66 |
| exec_sponsor=True | 6 | 0 | 6 |
| **Total** | **65** | **7** | **72** |

### Seats

#### Enterprise (n=353)

| | has_csm=False | has_csm=True | Total |
|---|---:|---:|---:|
| exec_sponsor=False | 48 | 0 | 48 |
| exec_sponsor=True | 74 | 231 | 305 |
| **Total** | **122** | **231** | **353** |

#### Mid-Market (n=350)

| | has_csm=False | has_csm=True | Total |
|---|---:|---:|---:|
| exec_sponsor=False | 205 | 104 | 309 |
| exec_sponsor=True | 19 | 22 | 41 |
| **Total** | **224** | **126** | **350** |

#### SMB (n=296)

| | has_csm=False | has_csm=True | Total |
|---|---:|---:|---:|
| exec_sponsor=False | 237 | 28 | 265 |
| exec_sponsor=True | 31 | 0 | 31 |
| **Total** | **268** | **28** | **296** |

**Observações factuais:**
- **Enterprise:** 9 das 14 contas têm ambos (sponsor + CSM); 0 contas têm só CSM sem sponsor. Entre os seats com sponsor, 76% também têm CSM.
- **Mid-Market:** apenas 2 contas (seats: 22) têm ambos; sponsor e CSM aparecem de forma relativamente independente. Entre contas sem sponsor, 38% têm CSM (10 de 26).
- **SMB:** **0 contas têm ambos simultaneamente**. As 6 contas com sponsor nunca têm CSM; as 7 contas com CSM nunca têm sponsor. Mesmo padrão em seats (0 seats com ambos).

---

## Resumo em uma tabela

| Segment | n contas | % contas c/ sponsor | % seats c/ sponsor | Mediana seats (c/ sp vs s/ sp) | Mediana MRR (c/ sp vs s/ sp) | Consistência accounts↔seats | Sobreposição sponsor+CSM (contas) |
|---|---:|---:|---:|---|---|---:|---:|
| Enterprise | 14 | 85.7% | 86.4% | 37.5 vs 34.0 | 9.000 vs 8.160 | 100% | 9 (64%) |
| Mid-Market | 30 | 13.3% | 11.7% | 12.5 vs 16.5 | 2.250 vs 2.970 | 100% | 2 (7%) |
| SMB | 72 | 8.3% | 10.5% | 6.0 vs 5.0 | 840 vs 700 | 100% | **0** |

---

## Caveats finais

- **Amostras pequenas** em Mid-Market (n=4 contas com sponsor) e SMB (n=6) — qualquer leitura sobre "efeito" de sponsor nessas células é frágil.
- `exec_sponsor` é **atributo binário**; o pack não traz força/engajamento do sponsor (visita frequência, cargo, etc.).
- Nenhum dado indica **quando** o sponsor foi atribuído; pode ter sido na venda ou em qualquer ponto depois.
- Nada neste arquivo infere causalidade entre `exec_sponsor` e retenção, MRR ou qualquer outcome.
