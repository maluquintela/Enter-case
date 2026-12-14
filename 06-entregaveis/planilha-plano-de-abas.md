# Planilha de apoio: plano de abas (o que saiu do documento e vai para cá)

Regra: toda cifra do documento tem uma célula de origem na planilha. Scripts de origem em `03-dados/analises/`.

| Aba | Conteúdo | Vem do documento (v0) |
|---|---|---|
| 0. Leia-me e fontes | Definições (ativo = uso nos últimos ~21 dias antes de 2026-05-31; retenção na semana 8 = ativo ou com mais de 8 semanas ativas; ritmo = média de ações por semana > 10), limites dos dados (cabeçalho na linha 4, segmento sujo, sem série semanal) | nota do cabeçalho |
| 1. Sinais (análise estruturada) | Tabela do ritmo (87/223; 91%/18%); FV × ritmo (2×2: 78, 25, 97, 150 seats e % ativos); CSM, sponsor, qualidade, persona, amplitude de features, Feature X; efeito de colegas e tamanho da conta; faixas de ações por semana; timing das perdas (semana 1, 2–3, 4–8, 9+) por FV; pools (203 sem ritmo: 121 e 82) | "O que não move", detalhes do diagnóstico |
| 2. Escolha de segmento | Tabela completa MM × SMB × Enterprise (seats, retenção semana 8, perdas em 4 semanas, entrada mensal e janelas de 2/3/6/17 meses, logos novos por semestre, MRR e participação, MRR em risco, vazamento, CSM, sponsor, FV, seats por logo, perda esperada por coorte); evidências pró-SMB; evidências de Enterprise (31%, zero logos em risco, FV +0,6, coortes 2026T1); mesma aposta aplicada aos três (+2,3 / +1,1 / +2,0 seats) | tabela de 13 linhas e parágrafos de SMB e Enterprise |
| 3. Modelo (premissas) | Entradas editáveis: seats novos por mês (21,5), linha de base de retenção na semana 8 (38,4%), parcela com ritmo (28,1%), aumento de ritmo (pontos), parcela causal (50%), retenção com e sem ritmo (90,8% e 17,9%), preço (R$ 180), persistência (0,84), entrada total e linha de base combinada (192 seats; 57,3%) | "Por que estas premissas" |
| 4. Trajetória de 90 dias | Coortes semanais de 21,5/4,33 seats; curva-base (semanas 4/8/12 da tabela de coortes de MM) e curva do plano (base + aumento proporcional); seats ativos, seats salvos acumulados, receita acumulada; tudo em fórmulas ligadas à aba 3 | cenário e cadeia |
| 5. Cenários e sensibilidade | Conservador / base / otimista (+5/+10/+15; 50/50/100%) e grade aumento × parcela causal para retenção, seats e receita | tabela de cenários |
| 6. Contrapesos | Valores de hoje (50%, 91%, 40%) e limites (45%, 85%, 45%), com a fonte | tabela de contrapesos |

Fórmulas centrais (aba 3): Δretenção = parcela causal × aumento de ritmo × (retenção com ritmo − sem ritmo); seats salvos = seats novos × Δretenção; receita anual = seats salvos × preço × 12 × persistência; retenção combinada = seats salvos ÷ seats novos totais. Mudar qualquer premissa move a métrica, a retenção e a receita juntas.
