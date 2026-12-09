# Plano de ação priorizado

> Ordem pensada para maximizar o resultado, não só a sequência cronológica. Decisões de conteúdo continuam sendo suas (🔶).
> Este plano refina `plano-de-etapas.md`.

## O que a banca mais valoriza (pelo briefing)
1. **Impact math** = "a espinha do case" (modelo vivo, premissas explícitas, sem hand-waving).
2. **Seção "NOT to pursue"** = "prestamos muita atenção".
3. **Julgamento sobre os dados**: em quais sinais confiar, o que descartar, separar sintoma de causa.
4. **Consistência**: os mesmos números no doc, no modelo e no protótipo.
5. **Decisões dentro do protótipo** (não polimento) e a escolha entre duas opções defensáveis.
Prazo: 1 semana · Esforço: ~8h · Inglês.

## Prioridades (em ordem)

### P0 — Desbloqueios (hoje, ~30 min)
- Obter `shift-copilot-case-data.xlsx` → `03-dados/` (sem ele nada avança).
- Enviar **perguntas de ambiguidade** a vaz@getenter.ai o quanto antes (a resposta pode demorar): definição oficial de retenção, data de referência dos dados, origem do "90 dias".
- 🔶 Fixar a data de entrega e o calendário.

### P1 — Dados confiáveis (~1–1,5h)
Ler as notas "read me", reconciliar totais entre abas, mapear o que é inconsistente. Sem isso, qualquer conclusão é frágil, e a banca avalia exatamente isso.

### P2 — Diagnóstico quantitativo (~1,5–2h)
Onde a retenção vaza (segmento, coorte, ciclo de vida, first value, CSM/sponsor, Feature X, qualidade), tamanho de cada pool em seats e MRR, e sintoma × causa (cuidado com confundidores: segmento, tamanho, viés de sobrevivência).

### P3 — Triangulação qualitativa (~1h)
Entrevistas, tickets, churn notes e feature requests contra os números. Amostras não aleatórias: usar para explicar o "porquê", não para dimensionar.

### P4 — 🔶 Problema, aposta e "NOT to pursue" (~1h) — **seu momento de decisão**
Lista curta de candidatos com pool, evidência, alavancabilidade e tempo para lançar. Escrever o argumento dos 2–3 descartados **neste momento**, com a análise fresca. Registrar em `04-decisoes/`.

### P5 — Modelo na planilha (~1,5h) — **maior peso na avaliação**
Métrica computável → retenção geral → seats → receita; baseline + 90 dias; 2–3 premissas editáveis; leading indicator e counter-metrics com valores de hoje. Fazer **antes** do protótipo, para o protótipo encarnar a premissa do modelo.

### P6 — Protótipo + design doc de 1 página (~1,5–2h)
Uma superfície, 1–3 telas, estados críticos. Deve ser possível apontar na tela o que produz o número do modelo. 🔶 2–3 decisões com a alternativa séria rejeitada.

### P7 — Documento de 4 páginas (~1h)
Escrito por último, a partir do que já existe. Em inglês, para fundadores que já conhecem o produto.

### P8 — Consistência e ensaio (~0,5–1h)
Conferir os mesmos números nos 3 entregáveis, testar "mude uma premissa", e ensaiar perguntas de founder para os 60 min.

## O que NÃO cortar se o tempo apertar
Impact math, "NOT to pursue", consistência entre entregáveis.
## Onde simplificar
Profundidade do qualitativo (P3), polimento do protótipo (P6), número de abas de análise (P2).

## Riscos
- Escolher a aposta antes dos dados (ancoragem).
- Correlação tratada como causa.
- Bet grande demais para "ship first".
- Modelo e protótipo contando histórias diferentes.
- Doc acima de 4 páginas.
