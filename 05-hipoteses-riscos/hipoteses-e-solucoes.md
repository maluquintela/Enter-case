> **Atualização 2026-12-14 (2):** a hipótese foi separada em H-A (primeiro valor) e H-B (ritmo de uso); o usuário escolheu a H-B. Ver `04-decisoes/2026-12-14-hipotese-b-ritmo-de-uso-mm.md`.
>
> **Atualização 2026-12-14:** o usuário mudou o foco de SMB para Mid-Market (ver `04-decisoes/2026-12-14-foco-muda-para-mm.md`). Os números de SMB abaixo ficam como histórico e como argumento para *NOT to pursue*; o funil de MM está em `03-dados/analises/05_funil_e_timing_mm.py`.

# Hipóteses, brainstorm de soluções e análises de sensibilidade (estado em 2026-12-13)

> Regra do projeto: o usuário decide. Este arquivo registra o que foi levantado e o que ele já decidiu. Itens marcados 🔶 ainda são decisão dele.
> Todos os números vêm de `03-dados/shift-copilot-case-data.xlsx` (extração 2026-05-31; cabeçalho na linha 4 → `header=3`; `seats.segment` precisa ser normalizado).

## 1. Hipótese priorizada pelo usuário (decidido)
**Se o produto levar o seat SMB a repetir um uso valioso nas 2–3 primeiras semanas, então ele cria o hábito e a survival de SMB sobe.**
(Unifica o que eram H1 primeiro valor, H2 hábito/retorno e H5 queda na semana 1.)

### Funil SMB (por 100 seats onboarded)
- 51,4% chegam ao FV@D7; destes, 32,2% ficam ativos (≈16,5 ativos, ≈35 perdidos).
- 48,6% não chegam ao FV; destes, 16,7% ficam ativos (≈8 ativos, ≈41 perdidos).
- Soma = 24,7% (survival hoje, confere). 46% dos seats SMB perdidos JÁ tinham tido FV → metade da perda está na etapa "voltar", não na etapa "primeiro valor".
- Saída precoce SMB: 62,8% dos seats onboarded saem com ≤4 semanas ativas (186/296); 52% dos perdidos (116/223) saem com 1 semana ativa. Ações semanais médias: ativos 15,9 vs churned 2,8.

### Alavancas comparadas (mesma suposição de causalidade; tetos otimistas, não previsões)
| Alavanca | Efeito simulado em SMB | Base | Fraqueza |
|---|---|---|---|
| FV@D7 → 70% / 80% | +2,9 / +4,4–4,5 pp | 296 seats | Teto de survival com FV=100% é 32,2% (+7,5 pp); FV sozinho não basta |
| Hábito: p(active\|FV) 40/50/60% (FV fixo em 51,4%) | +4,2 / +9,1 / +14,3 pp | 296 seats | "Hábito" não está medido; precisa de proxy; esforço para mover p(active\|FV) é desconhecido |
| Sponsor artificial 50% / 100% do gap | +5,4 / +10,8 pp | **31 seats SMB com sponsor** | IC 95% do gap (+12,1 pp) ≈ −5 a +30 pp (inclui zero); seleção; o CSM (que empurra uso) tem delta −3,6 pp, sugerindo que o sponsor age por autoridade interna, difícil de replicar |

- As simulações reaplicam o efeito sobre o ESTOQUE atual de seats. Para 90 dias só valem seats novos: SMB entra ~4–5/mês (maio 4, abril 5; premissa: ~13 seats em 90 dias). +2,9 pp sobre ~13 seats ≈ 0,4 seat. A matemática de impacto de SMB isolada é pequena; o argumento mais forte é a hipótese também valer para MM (23–24 seats/mês).
- Proposta de interpretação (sparring, não decisão): o "sponsor artificial" é uma forma de implementar a hipótese de hábito (quem traz o seat de volta), não uma hipótese concorrente. Em MM o efeito do sponsor é maior (+20,2 pp, 41 seats com sponsor) do que em SMB (+12,1), o que tensiona o foco SMB.

## 2. Brainstorm de soluções (passo 5, divergente — NADA priorizado)
Organizado pelo ciclo do hábito: gatilho → ação fácil → recompensa → investimento.

**Gatilho:** 1 recap semanal (segunda) feito pelo produto (INT-02, weekly digest pedido por 6 contas) · 2 briefing matinal curto · 3 resultado pronto (agente faz algo e avisa) · 4 gatilho por evento (preparação antes de reunião, rascunho para e-mail) · 5 retomar trabalho parado · 6 mensagem onde a pessoa já está (Slack/Teams/e-mail/WhatsApp).
**Ação:** 7 rotina com um clique ("faça isso toda semana") · 8 rotinas prontas por função · 9 extensão/atalho no navegador ou e-mail · 10 responder com um toque (aprovar/enviar).
**Recompensa:** 11 "o que seu agente fez esta semana" (tempo economizado) · 12 antes e depois.
**Investimento:** 13 memória personalizada · 14 biblioteca pessoal de rotinas · 15 conexão progressiva de fontes.
**Compromisso/estrutura:** 16 agendar a próxima volta no onboarding ("segunda 9h") · 17 segunda tarefa imediata após o primeiro valor · 18 trilha das 3 semanas (risco de gamificação vazia).
**Equipe:** 19 compartilhar resultado com colega · 20 recap do time · 21 convite de colega ao seat inativo.
**Fora do produto puro:** 22 painel de seat em risco para o dono da conta (toca H3) · 23 crédito/desconto por uso (preço) · 24 reaproveitar seat inativo (não resolve retenção).

Pontuação provisória do assistente (●/◐/○ nos critérios: ataca o retorno, sinal em 2–3 semanas, funciona sem CSM, cabe no protótipo, serve também a MM, evidência): maiores combinações 1, 7, 16, 17, 3. Sugestão de fluxo único para protótipo: bom primeiro uso → produto propõe repetir → agendar o recap no onboarding (16) → recap chega mostrando o que o agente fez (1+11). Ressalva: a evidência do recap vem de uma conta Enterprise com CSM (INT-02); a transferência para SMB é suposição.

## 3. Pendências e análises (itens 1 e 3 executados em 2026-12-13: ver `analise-cadencia-e-fv.md`)
1. Entre seats SMB COM FV, o que separa os que ficaram (32%) dos que saíram (68%)? (uso nas semanas 1–3 → valida o proxy de hábito). Primeiro confirmar quais colunas permitem medir uso por semana.
2. Sponsor × FV × uso na semana 1: se seats com sponsor já diferem na semana 1, é seleção; se divergem só depois da semana 2, o sponsor pode agir ao longo do tempo.
3. Definir métrica de hábito candidata (ex.: ação em 2 semanas distintas nas primeiras 3 semanas) e confirmar se é calculável.
4. 🔶 Critério explícito de "SMB e não MM".
5. 🔶 Passo 6: escolher 1 solução com justificativa; passo 7: MVP vs nice to have; passo 8: métricas (North Star, leading indicator das semanas 2–3, counter-metrics).
6. 🔶 Confirmar quais problemas vão para *What I decided NOT to pursue* (candidatos: sponsor/H3, qualidade/H4, MM como foco, expansão Enterprise/Feature Y, aquisição SMB).

## 4. Correções ao fluxograma manuscrito do usuário
- "maior perda na w2" → semana 1 (`weeks_active` começa em 1; as faixas do EDA original estavam deslocadas em uma semana).
- "296 seats/700" → 296/999 (29,6%).
- Survival hoje (24,7%) ≠ retenção na semana 24 (23,4%): populações diferentes.
