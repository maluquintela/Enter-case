# Shortlist de soluções para a H-B em MM (passo 5 → 6; escolha final é do usuário)
Script: `03-dados/analises/08_evidencias_para_solucoes_mm.py`. "Ritmo" = >10 ações/semana em média (premissa; `avg_weekly_actions` de perdidos é histórica).

## Evidências usadas para cortar e manter
| Achado (MM, 350 seats) | Dado | Consequência |
|---|---|---|
| Quase toda perda é falta de ritmo | 203 de 216 perdidos sem ritmo: 121 sem FV, 82 com FV; só 13 perdidos tinham ritmo | A solução precisa levar ao ritmo, não só ao FV |
| A janela é de dias | Com FV e sem ritmo, perdidos: 39% saem com ≤1 semana, 55% ≤2, 63% ≤3. Sem FV: 47%, 64%, 75% | Gatilhos só semanais chegam tarde para ~40–47% |
| Seat em risco identificável | 97 seats com FV e sem ritmo: 85% saem | Alvo claro para um gatilho de retorno |
| Colegas importam (moderado) | Com FV próprio: 40% ficam se poucos colegas tiveram FV, ~50% se muitos. Sem FV próprio: 22% → 38% | Mecanismos de equipe têm indício, não prova (confusão de conta) |
| Conta maior, menos ritmo | Contas ≤11 seats: 43% ficam, 37% com ritmo; 15–19 seats: 36% e 22% | Onboarding de conta/time pode importar |
| Amplitude de features não é alavanca independente | Sem ritmo, ≥6 features: 6% ficam vs 20% com menos. Com ritmo: 83% vs 93% | Cortar "usar mais features" como estratégia |
| Qualidade pesa pouco no ritmo | Ritmo: 26% (reportou problema) vs 32% | Guardrail, não aposta central |
| Persona: diferença modesta | Ritmo de 17% (Analyst) a 36% (Associate); ficam 26%–46%; 42–56 seats por grupo | Segmentação por persona é secundária |
| Feature X | Ritmo 42% (n=107) vs 24%; ficam 44% vs 36%. O que é Feature X não está definido no briefing (pergunta para o live) | Não usar sem definição |

## Funil de corte (30 ideias → 4 opções + 1 guardrail)
Cortadas: 29 e 30 (CSM sem efeito; preço); 15 (Goodhart); 23–25 (investimento: sem evidência independente); 12, 13, 22, 8 (integrações, pesadas para um protótipo); 4 (passiva); 26–28 como aposta central (viram guardrail).

## Opções que restaram
1. **Primeira tarefa que já nasce rotina** (ideias 1, 3, 10, 11, 7): guiar ao primeiro resultado com uma tarefa que se repete e agendar a volta já na sessão. Pool: os 203 perdidos sem ritmo.
2. **Sequência de convites de retorno nos dias 2–10, com consentimento** (6 revisada, 9): dispara para seats com FV e sem repetição; o produto só executa após o aceite do usuário. Pool: 97 seats em risco. (A ideia 14, que age sem comando, está em conflito com o princípio e pendente.)
3. **Recap semanal de valor** (5): tem pedido (6 contas) e INT-02, mas chega depois da semana 1 (39–47% das perdas já ocorreram).
4. **Time e conta** (16, 18, 20, 21): compartilhar, convidar colegas inativos, painel de adoção, kickoff guiado. Indício moderado, construção maior.
Guardrail: primeiro resultado com fonte citada (versão leve de 2/26).
