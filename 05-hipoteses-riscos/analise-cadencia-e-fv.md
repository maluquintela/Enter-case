# Análise: cadência de uso e seats com FV que ficam vs saem (2026-12-13)

Fonte: `03-dados/shift-copilot-case-data.xlsx`, aba `seats` (999 seats, segmento normalizado, 0 sem segmento). Scripts em `03-dados/analises/`.
**Limite central:** a planilha NÃO tem série semanal por seat. Só há `avg_weekly_actions` (para perdidos, é a média histórica), `features_used_count`, `weeks_active`, `last_active_date`. O proxy "ação em 2 semanas distintas nas semanas 1–3" não é calculável.

## 1. Cadência natural (seats ativos, dias desde o último uso até 2026-05-31)
| Segmento | n ativos | ≤3 d | 4–7 d | 8–21 d | >21 d | Mediana de ações/semana | Ativos com ≤3 ações/sem |
|---|---|---|---|---|---|---|---|
| SMB | 73 | 53% | 44% | 2% | 0% | 15,9 | 15% |
| Mid-Market | 134 | 51% | 44% | 4% | 0% | 15,9 | 13% |
| Enterprise | 259 | 61% | 36% | 3% | 0% | 16,4 | 15% |
- 97% dos ativos SMB usaram nos últimos 7 dias. Apesar de "ativo" = uso em ~3 semanas, quase ninguém está na faixa 8–21 dias: ou usa toda semana ou já saiu. Cadência de quem fica: pelo menos semanal (diária vs semanal não dá para separar só com `last_active_date`).

## 2. Seats SMB com FV: quem fica (49) vs quem sai (103)
- Timing da perda (SMB, FV=True, perdidos): 46% saem com ≤1 semana ativa, 64% ≤2, 80% ≤3, 91% ≤8; mediana 2. A janela é de dias a 3 semanas após o primeiro valor.
- Intensidade separa quase perfeitamente: mediana de ações/semana 20,0 (ativos) vs 3,5 (perdidos); AUC 0,94. % ativo por faixa de ações/semana (SMB, FV): ≤3: 4% (2/49) · 3–6: 6% (2/34) · 6–10: 11% (2/19) · 10–15: 53% (8/15) · 15–20: 100% (11/11) · >20: 100% (24/24).
- Mesmo comparando seats com janela de observação parecida (3–8 semanas), FV=True: SMB+MM AUC 0,91 (14 ativos vs 57 perdidos); ≤6 ações/sem: 5% ativos, >15: 100%. SMB isolado: só 4 ativos jovens (amostra pequena).
- Outros sinais em SMB com FV: features usadas AUC 0,65 (≥7 features: 50% ativos vs 22–27%); Feature X 47% vs 26% (n=47/105); quality issue 22% vs 36% (n=41/111); sponsor 47% vs 30% (n=19/133); CSM n=13 sem sinal.
- MM com FV: ativos 46,9%; mesma separação por intensidade (AUC 0,90); sponsor 68% (n=25) vs 43%.

## Cuidados
1. **Circularidade:** `avg_weekly_actions` é em parte consequência de ficar (quem usa 15+/sem tem mais chance de ter usado nos últimos dias). É forte associação, não prova de que uma intervenção precoce funcione.
2. **Sem série temporal:** não dá para saber se a intensidade nas semanas 1–3 já prediz. Para o case, é premissa declarada; para o produto real, precisa de instrumentação.
3. **Separação quase perfeita (100% acima de 15 ações/sem) é incomum**; tratar como direcional, não como lei.
4. Risco de Goodhart: empurrar ações vazias não cria hábito.

## Leitura (sparring; decisão é do usuário)
- FV não é o que distingue quem fica: **a intensidade de uso** distingue. Reforça a hipótese de hábito e enfraquece FV como driver.
- Proxy de hábito candidato para o modelo: ações/semana ≥ ~10–15 (a validar).
- A janela de ação é curta (80% dos perdidos com FV saem em ≤3 semanas): um recap só na segunda-feira seguinte pode chegar tarde; o gatilho precisa agir nos primeiros dias.
