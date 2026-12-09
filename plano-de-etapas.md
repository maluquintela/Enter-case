# Plano de etapas (brainstorm) — rascunho para você editar

> Só planejamento e contexto. **Nenhuma decisão de conteúdo foi tomada aqui**: onde há escolha, ela está marcada como 🔶 **DECISÃO SUA**.
> Orçamento do case: ~8h (se passar de 10h, simplificar). Prazo: 1 semana após receber o briefing.
> Entrega em **inglês**.

## Lógica de ordem
O case se encadeia assim: **dados → diagnóstico → problema/aposta → modelo (impact math) → protótipo → documento**.
O documento é o último a ser escrito; o modelo e o protótipo precisam contar a mesma história ("mesmos números nos três").

---

## Etapa 0 — Setup e ambiguidades (~0,5h)
- Receber/colocar `shift-copilot-case-data.xlsx` em `03-dados/` (ainda não está no repo).
- Abrir o vídeo de referência do Copilot (link "Here", minutos 3–6 do primer) e anotar o que vê em `01-empresa-mercado/`.
- Listar **ambiguidades reais do briefing** para perguntar a vaz@getenter.ai (eles resolvem ambiguidade de instrução, não lacuna de dados). Quanto antes, melhor: a resposta pode demorar.
  - Candidatas já visíveis: qual definição de "retenção" é a oficial (semana 4/8/12/24)? "90 dias" do modelo começa de quando? Qual a data de referência "hoje" dos dados?
- 🔶 Decidir o calendário dos 7 dias e os blocos de horas.

## Etapa 1 — Higiene e leitura dos dados (~1–1,5h)
- Ler a nota "read me" de **cada** aba (caveats conhecidos) e registrar em `03-dados/`.
- Mapear o que é confiável × suspeito: valores inconsistentes, campos não logados, texto livre, itens compilados por pessoas diferentes.
- Validar chaves e joins (`account_id`) e reconciliar totais entre abas (ex.: seats em `accounts` × `seats`; MRR; `cohort_retention` × `seats`).
- Normalizar só o que for necessário para sustentar conclusões.
- 🔶 Decidir quais sinais confiar, quais descartar, o que normalizar (isso é parte explícita da avaliação).
- Saída: `03-dados/qualidade-dos-dados.md` + premissas declaradas em `05-hipoteses-riscos/`.

## Etapa 2 — Diagnóstico quantitativo (~1,5–2h)
Perguntas que a Diagnosis exige (o tamanho de cada pool importa):
- **Onde** a retenção vaza: por segmento, por persona, por coorte de onboarding, por momento do ciclo (semana 4 → 8 → 12 → 24), por status de CSM/sponsor, por first value até dia 7, por uso da Feature X, por incidentes de qualidade.
- **Quem** move os números × quem não move (e quanto vale cada pool em seats e MRR).
- **Sintoma × causa:** o que só *parece* causar retenção (ex.: correlações confundidas por segmento, CSM, viés de sobrevivência, tamanho de conta).
- Atenção a vieses: entrevistas são amostra não aleatória; tickets são amostra; churn notes são narrativa de CS.
- Saída: abas de análise na planilha + `01-empresa-mercado/` / `03-dados/` com achados.

## Etapa 3 — Diagnóstico qualitativo (~1h)
- Cruzar `user_interviews`, `support_tickets`, `cs_churn_notes`, `feature_requests` com os achados quantitativos (triangular: o número e a história apontam para o mesmo lugar?).
- Cuidar de: pedido de feature ≠ causa de churn; ruído de ticket; narrativa de CS pode racionalizar.
- Saída: `02-usuarios/` com padrões, citações e a conta de origem de cada.

## Etapa 4 — Escolha do problema e da aposta (~1h) — **o momento mais seu**
- Montar uma lista curta de candidatos a problema, cada um com: tamanho do pool, evidência (quanti + quali), alavancabilidade, tempo para lançar.
- 🔶 **DECISÃO SUA:** qual problema atacar, qual a aposta, e quais 2–3 problemas **não** perseguir (e o argumento — a banca "presta atenção especial" nisso).
- Registrar em `04-decisoes/` o *porquê* e as alternativas descartadas. Escrever o argumento de "não perseguir" já aqui, enquanto a análise está fresca.
- Checagens de coerência antes de seguir: a aposta é específica (quem, qual mudança de comportamento)? Cabe em "ship first" rápido? Há métrica computável?

## Etapa 5 — Modelo / impact math na planilha (~1,5h)
- 🔶 Definir a **métrica de resultado** (qual retenção, em quais seats, qual janela) de forma computável.
- Montar a cadeia: métrica da aposta → retenção geral de seats → seats → receita (usando preço/MRR/`unit_economics`).
- Baseline hoje + trajetória de 90 dias + 2–3 premissas-motor em células editáveis (para mudar ao vivo na sessão).
- 🔶 Definir leading indicator (valor hoje e meta nas semanas 2–3) e counter-metrics (valor hoje e limiar de recuo) — ambos com valores calculados dos dados.
- Declarar todas as premissas (dado faltando → declare e siga).
- Saída: planilha com abas `analysis_*` e `model`.

## Etapa 6 — Protótipo + design doc de 1 página (~1,5–2h)
- Definir a superfície única, 1 fluxo, 1–3 telas e estados críticos (quem é o "usuário": final ou interno/CSM?).
- Ele precisa **encarnar a premissa que move o modelo**: ser capaz de apontar na tela o que produz o número.
- 🔶 Escolher 2–3 decisões de design e a alternativa séria rejeitada de cada (mais valor entre duas opções defensáveis do que a óbvia).
- Escolher ferramenta (ex.: HTML gerado com IA, Figma, outro) — polimento não é avaliado.
- Registrar o log de build (não conta nas 4 páginas).

## Etapa 7 — Documento de até 4 páginas (~1h)
- Ordem fixa: Diagnosis → Where you will focus → What you decided NOT to pursue.
- ~1.600–2.000 palavras no total; ~400–500/página (Arial 11, 1,15, margens 1").
- Reservar espaço: Focus é a seção mais pesada (why, bet, ship first, impact math, leading indicator, counter-metrics).
- Em inglês; escrito para fundadores que já conhecem o produto (sem explicar o óbvio).

## Etapa 8 — Consistência e revisão (~0,5–1h)
- Checklist final: os **mesmos números** no documento, no modelo e no protótipo.
- Teste do "mude uma premissa": retenção e receita se movem juntas?
- Teste da pergunta de founder: para cada número do doc, dá para mostrar a célula de origem na planilha?
- Ensaiar as perguntas prováveis da sessão de 60 min.
- Enviar a vaz@getenter.ai.

---

## Orçamento de horas (referência, ajuste como quiser)
| Etapa | Horas |
|---|---|
| 0 Setup/ambiguidades | 0,5 |
| 1 Higiene dos dados | 1–1,5 |
| 2 Diagnóstico quanti | 1,5–2 |
| 3 Diagnóstico quali | 1 |
| 4 Problema e aposta | 1 |
| 5 Modelo | 1,5 |
| 6 Protótipo + design doc | 1,5–2 |
| 7 Documento | 1 |
| 8 Revisão e envio | 0,5–1 |
| **Total** | **~9–11h** → precisa apertar para ~8h |

Onde simplificar se estourar: escopo do diagnóstico qualitativo (Etapa 3) e polimento do protótipo (Etapa 6). **Não** cortar: impact math, a seção "NOT to pursue" e a consistência entre os 3 entregáveis.

## Riscos a observar
- Escolher a aposta antes de olhar os dados (ancoragem).
- Confundir correlação com causa (CSM, sponsor, tamanho de conta, Feature X, first value).
- Modelo desconectado do protótipo (a banca vai pedir para apontar na tela).
- Bet grande demais para "ship first" rápido.
- Doc estourando 4 páginas.

## Perguntas para você (para eu ajustar este plano)
1. Quando você recebeu o briefing (para fechar o calendário dos 7 dias)?
2. Você já tem a planilha `shift-copilot-case-data.xlsx`? Se sim, envie para eu colocar em `03-dados/`.
3. Quer que eu faça a análise exploratória dos dados (só levantar achados, sem escolher o problema) ou prefere conduzir você mesma(o) e usar-me como sparring?
4. Ferramenta preferida para o protótipo?
5. Algum conhecimento prévio sobre a Shift/Enter ou o processo seletivo que valha registrar em `01-empresa-mercado/`?
