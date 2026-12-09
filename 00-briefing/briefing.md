# Briefing — Enter | Case: Product Manager (Shift · Retention)

Fonte: `Case_-_Product_Manager.pdf` (transcrição fiel do essencial; o PDF é a fonte de verdade).

## Situação
- Você acabou de entrar na **Shift** (empresa brasileira de IA enterprise, Series B, ~140 pessoas) como PM e é dona(o) de **retenção do Shift Copilot**, o produto core.
- Missão: preparar materiais para uma **working session de 60 min** com os **fundadores e o Head of Product** — apresentar seu foco de retenção (qual problema priorizar, por quê, qual a aposta principal) e percorrer o protótipo.
- Audiência: fundadores que controlam roadmap e orçamento, já conhecem o produto, decidem se bancam o plano.

## Entregáveis (3, enviados antes da sessão)
1. **Documento escrito, até 4 páginas.** Sem slides. Parágrafos + conteúdo estruturado. (Build log e planilha não contam.) ~400–500 palavras/página (Arial 11, espaçamento 1,15, margens 1").
2. **Protótipo da aposta mais importante**, em qualquer ferramenta, ~1–2h de build, **+ design doc de 1 página**.
3. **Planilha de apoio**: análise de dados estruturada **+ modelo orientado por fórmulas**.

## Diretrizes gerais
- **Régua:** "teria orgulho de lançar isto?" Capriche nos detalhes.
- **Squad é dado:** assuma time já montado como você desenharia (eng, design etc.). O plano é sobre o que fazer com ele, não contratar/reestruturar.
- **Pode usar qualquer ferramenta, inclusive IA.** Avaliam o julgamento, não quem digitou.
- **Prazo:** entregar tudo em **1 semana** após receber o briefing, por e-mail para vaz@getenter.ai.
- **Esforço:** ~8h de trabalho; se chegar a 10h+, simplifique.
- **Idioma:** todos os entregáveis em **inglês**.
- **Briefing pouco claro → pergunte.** Ambiguidades reais de instrução eles resolvem.
- **Dado faltando/ambíguo → declare a premissa e siga.** Testam julgamento sob informação incompleta, não exaustividade.

## Product primer
- **O que é:** agente de IA embutido no workflow do cliente enterprise. Usuário pergunta/pede rascunhos; o Copilot responde com base nos documentos/dados do próprio cliente, às vezes com referências às fontes.
- **Quem usa:** knowledge workers (analistas, gerentes, especialistas de operações), in-app, web. Cada usuário = **"seat"**.
- **Como vende:** por seat, contratos anuais. Cliente = "account"/"logo" compra bloco de seats. Logos grandes: CSM dedicado + executive sponsor; menores: self-serve.
- **Seat saudável:** forma hábito, volta e usa semana após semana. **Retenção é medida no nível do seat** (ainda ativo N semanas após onboarding) e sobe para saúde da conta e receita.
- **Segmentos:** Enterprise, Mid-Market, SMB — comportam-se muito diferente.
- Você **não** reproduz o Copilot: desenha uma **nova intervenção por cima dele**. Ninguém viu o que você vai propor; só precisa de scaffolding suficiente para ser coerente.

## Dados (shift-copilot-case-data.xlsx — ainda NÃO recebido no repo)
Abas: `accounts`, `seats`, `cohort_retention`, `engagement_trends`, `support_tickets`, `cs_churn_notes`, `user_interviews` (~20 trechos, amostra não aleatória), `feature_requests`, `unit_economics`. Cada aba tem nota "read me" com caveats. Dados são **bagunçados de propósito** (valores inconsistentes, campos não logados, texto livre, itens compilados por pessoas diferentes): parte da avaliação é decidir em quais sinais confiar, quais descartar, o que normalizar.

## Documento escrito — 3 perguntas, nesta ordem
### 1. Diagnosis
Leitura da situação antes de soluções. Onde está a alavanca real de retenção e onde não está? Quais seats, segmentos ou momentos do ciclo de vida movem os números, quais não, e qual o tamanho de cada pool? **Separar sintoma de causa.**

### 2. Where you will focus
Escolher **um problema** e **uma aposta**:
- **Why this problem** — por que é o mais relevante.
- **The bet** — o que é, para quem, qual mudança de comportamento; acionável sem perguntas de follow-up.
- **What ships first** — 2–3 requisitos inegociáveis; o que corta/adia para lançar rápido e por que é seguro cortar.
- **The impact math (espinha do case)** — uma métrica de resultado definida de forma computável (qual retenção, em quais seats, em qual janela); quanto a aposta a move; a cadeia até retenção geral de seats e daí a seats e receita. Mostrar a aritmética e as premissas, de modo que se possa mudar uma premissa e ver retenção/receita mexerem.
- **Leading indicator** — sinal das primeiras 2–3 semanas; valor hoje e meta.
- **Counter-metrics** — guardrails; valores hoje e limiar para recuar.

### 3. What you decided NOT to pursue
2–3 problemas que parecem importantes e defensáveis, deliberadamente despriorizados, com o argumento de por que parar é a decisão certa. **Seção com atenção especial.**

## Protótipo
- Superfície mais importante da aposta — onde ela "vira real" para um usuário. 1 fluxo, 1–3 telas, estados críticos. Não o produto todo.
- A aposta pode ser "por baixo do capô" (retrieval, pipeline de reengajamento, latência): prototipe o momento em que o usuário **sente** a diferença. "Usuário" pode ser interno (ex.: CSM). Se não aparece para ninguém, diga e explique como move retenção.
- Qualquer ferramenta, use IA, <2h. **Polimento não é avaliado — as decisões dentro do protótipo são.**
- **Intervenção, não clone.**
- Design doc de **no máximo 1 página**: (a) **premissas de design** (usuário, momento, estado de espírito); (b) **2–3 decisões-chave e caminhos não tomados** — para cada, a alternativa seriamente considerada e rejeitada e o que fez escolher esta. Interessa mais a escolha entre duas opções defensáveis do que a resposta óbvia.
- O protótipo deve **encarnar a premissa que move o modelo**: se o modelo diz que a superfície recupera X% de seats em decaimento, apontar na tela o que produz esse número.

## Planilha de apoio
- **Análise estruturada:** uma ou mais abas com sinais extraídos dos dados brutos. Sua visão, não reprodução fiel. Cobrir o que sustenta suas escolhas.
- **Modelo:** o "impact math" ao vivo, em fórmulas — mesma métrica, mesma cadeia até retenção e receita, mesmas premissas. Mostrar **baseline hoje**, **trajetória esperada em 90 dias**, **2–3 premissas** que a movem. Mudar uma premissa → métrica, retenção e receita se movem juntas.

## Checklist antes de enviar
- [ ] Doc ≤4 páginas, respondendo as 3 perguntas em ordem
- [ ] Protótipo da superfície-chave + design doc de 1 página
- [ ] Planilha: aba(s) de análise + modelo de 90 dias com fórmulas
- [ ] Doc, modelo e protótipo contam **uma história consistente** — os mesmos números em todos
- [ ] Enviado a vaz@getenter.ai dentro de 1 semana
