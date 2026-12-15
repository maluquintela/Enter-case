# Shift Copilot — Reconstrução do produto (hoje)

Reconstrução informada: cruza o **primer oficial** do case com os **sinais que a EDA deixou escapar** sobre o que a Shift realmente mede, cobra e opera. Onde o primer é omisso e os dados sugerem algo, declaro como **premissa**.

Fontes:
- Primer: `00-briefing/briefing.md`.
- EDA: `03-dados/analise_entrada_e_tendencia.md`, `03-dados/eda-exec-sponsor.md`, `03-dados/saidas/*.csv`.
- Contexto: `01-empresa-mercado/contexto-produto-vendas-segmentos.md`.

---

## 1. O que é o Shift Copilot — em uma frase

Um **agente de IA empresarial embedado no fluxo de trabalho** do cliente, que responde perguntas e produz rascunhos **fundamentados nos documentos e dados do próprio cliente**, com citações às fontes originais. Web app, acesso por *seat*, contratado anualmente.

É um *copiloto de trabalho do conhecimento* — não um chatbot genérico, não um assistente de código, não uma automação headless. O usuário dirige; o Copilot sugere e escreve.

---

## 2. Arquitetura do produto (como provavelmente está hoje)

### 2.1 Camadas

```
┌──────────────────────────────────────────────────────────┐
│  WEB APP (React)                                         │
│  • Chat/Ask  • Draft Workspace  • Sources panel          │
│  • Library (saved prompts, templates)  • History         │
└──────────────────────────────────────────────────────────┘
          │
┌──────────────────────────────────────────────────────────┐
│  COPILOT CORE                                            │
│  • Orchestrator (roteia Ask vs Draft vs Tool)            │
│  • RAG pipeline (retrieve → rank → ground → cite)        │
│  • Draft engine (templates + grounding)                  │
│  • Guardrails (PII, política, confidencialidade)         │
└──────────────────────────────────────────────────────────┘
          │
┌──────────────────────────────────────────────────────────┐
│  TENANT KNOWLEDGE LAYER  (por cliente, isolado)          │
│  • Document ingest (SharePoint, GDrive, S3, upload)      │
│  • Structured data connectors (Snowflake, Postgres, CSV) │
│  • Embeddings + índice vetorial por tenant               │
│  • Permissões herdadas da fonte                          │
└──────────────────────────────────────────────────────────┘
          │
┌──────────────────────────────────────────────────────────┐
│  MODEL LAYER                                             │
│  • LLM fornecido (Anthropic/OpenAI/Azure) — provedor     │
│    escolhido pelo cliente em contratos enterprise        │
│  • Modelos menores para re-ranking, classificação        │
└──────────────────────────────────────────────────────────┘
```

**Premissa:** o produto **não** é um modelo próprio treinado do zero — é um *orquestrador de IA aplicada* sobre LLMs de fronteira, com a defensibilidade vindo da camada de conhecimento do tenant, dos conectores, dos guardrails e da UX de trabalho. Isso é consistente com Shift ser Série B e ~140 pessoas (não escala de laboratório de modelo).

### 2.2 Dois modos de uso principais

| Modo | O que o usuário faz | O que recebe |
|---|---|---|
| **Ask** | Faz uma pergunta em linguagem natural ("como ficou o SLA do cliente X no último trimestre?") | Resposta curta + lista de 1–5 fontes com link direto para o trecho citado |
| **Draft** | Pede um rascunho ("rascunhe o e-mail de resposta a esta RFP") ou abre um template | Documento editável lado-a-lado com painel de fontes; aceita/edita trechos |

Ambos são *grounded*. Sem fontes recuperadas, o Copilot **declara incerteza** em vez de alucinar — essa é a promessa da marca para enterprise.

### 2.3 Superfícies (hoje)

- **Web app principal** (SPA). Modo escuro provável como padrão para enterprise.
- **Extensão de navegador** (premissa): para trazer contexto da aba atual.
- **Integrações pontuais no fluxo**: botão/painel dentro de SharePoint, Google Docs, Notion, Confluence, Teams, Slack. **Nem todos os conectores existem em todos os planos.**
- **API para automações internas do cliente** (premissa, só em Enterprise).

---

## 3. Modelo comercial (confirmado + inferido)

| Elemento | Detalhe |
|---|---|
| Unidade de venda | **Seat** (usuário nomeado) |
| Contrato | Anual, por bloco de seats |
| Cobrança | MRR contratado (`mrr_contracted`) × 12, pago anual ou trimestral |
| Expansão | Acréscimo de seats dentro do contrato (seat adds) |
| Churn | No nível de seat (deixa de usar) **e** de conta (não renova) |
| Segmentos | Enterprise · Mid-Market · SMB — comportamentos radicalmente diferentes |
| Acompanhamento | CSM dedicado para contas grandes · patrocinador executivo nas Enterprise · self-serve nas SMB |

**Tamanho real da base (EDA):**

| Segment | Contas | Seats onboarded | Seats ativos hoje | % ativos | MRR mediano por conta |
|---|---:|---:|---:|---:|---:|
| Enterprise | 14 | 353 | 259 | **73.4%** | R$ 9.000 |
| Mid-Market | 30 | 350 | 134 | **38.3%** | R$ 2.880 |
| SMB | 72 | 296 | 73 | **24.7%** | R$ 700 |
| **Total** | **116** | **999** | **466** | **46.6%** | — |

O produto está rodando em escala pequena-de-enterprise: **999 seats em 116 clientes**. Shift é uma empresa em busca de retenção, não de volume bruto.

### 3.1 Por que o Shift tem 3 tratamentos operacionais distintos

A EDA mostra que hoje a empresa **não trata todos os clientes igual**:

- **Enterprise:** 85.7% das contas têm *exec sponsor*; 64% têm CSM + sponsor juntos. É um produto **com toque de consultoria** nesse segmento.
- **Mid-Market:** híbrido confuso — só 13% têm sponsor, 40% têm CSM, raramente os dois. Nenhum tratamento vence.
- **SMB:** 0 contas têm CSM + sponsor ao mesmo tempo. **É self-serve de fato.** O produto precisa funcionar sozinho.

Isso é significativo porque indica que o Copilot provavelmente **foi construído e amadureceu com feedback de Enterprise** (onde há CSM próximo e sponsor ativo), e o SMB está consumindo um produto desenhado para outra realidade.

---

## 4. O que o produto mede sobre si mesmo (a instrumentação real)

Inferido dos nomes das tabelas (`cohort_retention`, `engagement_trends`, `quality_complaints`, `seats.status`) e das colunas dos *accounts* e *seats*:

### 4.1 No nível do seat
- `onboarded_date` — quando o usuário virou seat ativo pela primeira vez.
- `status` ∈ { `active`, `dormant`, `churned` } — com regra de ~3 semanas de inatividade para sair de `active`.
- `last_active_at` (premissa) — última sessão.
- `quality_complaint` boolean — o seat já reclamou da qualidade da resposta.
- Pertence a `account_id` com `segment`, `has_csm`, `exec_sponsor`.

### 4.2 No nível do engajamento (série temporal)
- `new_seats_onboarded` por mês — bate com a contagem de `seats`, confirmado.
- Provável: usos/semana, perguntas/semana, drafts criados/semana (não visível na EDA, mas o primer fala de "cria um hábito: volta e usa o Copilot semana após semana").

### 4.3 Coortes de retenção
- `cohort_retention` tem, por mês de onboarding e segmento, os percentuais de seats ainda ativos em **w4, w8, w12** (e provavelmente w1, w2, w16, w24).
- `cohort_size` confere com a contagem de seats daquele mês/segmento — a telemetria de coorte é coerente com a tabela de seats.

### 4.4 Qualidade
- Existe uma tabela `quality_complaints` e um contador `quality_incidents` em `accounts`.
- O `read_me` da aba admite: *"Status thresholds are our CS team's rough rule of thumb, applied inconsistently in the past."* **Tradução:** o cálculo de "conta saudável" é artesanal e não é confiável como verdade.

### 4.5 O que provavelmente *não* existe (gaps de instrumentação)

- **Classificação do pedido do usuário** ("era pergunta factual? rascunho? análise?"). Sem isso, não dá para medir utilidade por intenção.
- **Métrica de resposta aceita** ("o usuário usou o rascunho?", "copiou?", "editou e enviou?"). Sem isso, "ativo ≠ útil".
- **Grounding-rate observável** no nível de resposta ("esta resposta teve ≥1 fonte? o usuário clicou?").
- **Tempo até primeira resposta útil** por seat novo (o momento *aha*).
- **Vínculo entre quality_complaint e o conteúdo da resposta** — hoje parece ser só um flag.

Esses gaps importam porque **a retenção que o Shift vê hoje é "voltou na semana"**, não "teve valor". Uma aposta forte de retenção provavelmente precisa fechar pelo menos um desses gaps.

---

## 5. O que o produto *faz bem* hoje (inferido)

- **Grounding em documentos do cliente com citações.** É a promessa central; sem isso, não se vende enterprise.
- **Onboarding operado por CSM em Enterprise.** Resultado: w12 de Enterprise fica em 60–85%.
- **Entrega consistente em contratos anuais** — 86% das contas Enterprise têm patrocinador executivo, o que indica relação madura.
- **Escala multi-tenant com isolamento de dados** (requisito de qualquer venda enterprise brasileira; LGPD).

---

## 6. Onde o produto *trava* hoje (inferido dos dados)

### 6.1 Retenção por coorte, 2025 → 2026 (w12)

| Segment | 2025Q2 | 2025Q3 | 2025Q4 | 2026Q1 |
|---|---:|---:|---:|---:|
| Enterprise | 58.6% | **84.4%** | **81.9%** | 60.7% |
| Mid-Market | 35.2% | 29.7% | 35.0% | 28.2% |
| SMB | 27.2% | 23.0% | 18.4% | 29.2% |

- **Enterprise caiu 20pp no w12 entre 2025Q4 e 2026Q1.** Essa é a notícia mais importante da EDA. Caveat: n_seats menor em 2026Q1 (56 vs 72).
- **Mid-Market está estável no nível ruim** (~30% w12). O produto não cria hábito nesse segmento.
- **SMB é um rombo**: só 1 em cada 5 seats SMB continua ativo em w12.

### 6.2 Mix de entrada mudou

- Em 2025, SMB representava ~40% dos onboardings. Em 2026, caiu para <10%. Enterprise passou de 0 em jan/25 para 65 seats em maio/26.
- Provavelmente: **Shift está pivotando o GTM para Enterprise/Mid-Market** e deixando SMB se esvaziar por atrito.

### 6.3 Hipóteses mais prováveis do porquê

(Serão testadas em `05-hipoteses-riscos/`.)

1. O produto tem **curva de aprendizado alta** — exige exemplos, templates, contexto. Enterprise com CSM supera; SMB sozinho desiste.
2. A **qualidade do grounding depende do inventário de documentos do tenant.** Clientes SMB ingestam pouco conteúdo e o Copilot responde pior — retenção reflete isso.
3. O **catálogo de use cases out-of-the-box** não cobre o trabalho repetitivo de analistas SMB/Mid-Market. Não há o "verbo matador" para cada persona.
4. A **percepção de qualidade** em Mid-Market é frágil (quality_complaints concentrados lá, hipótese) — uma resposta ruim queima o hábito.

---

## 7. O que o produto provavelmente **não** é (desmontando ambiguidades)

- **Não é um agente autônomo.** O usuário dirige cada interação.
- **Não é um workflow builder.** Não há "no-code automations" visíveis.
- **Não é um modelo fine-tuned por cliente.** É RAG + prompting + guardrails.
- **Não é uma plataforma de BI.** Lê dados estruturados, mas a saída é texto/rascunho, não dashboard.
- **Não é horizontal "para qualquer uso".** O primer diz "analistas, gestores, especialistas em operações" — é um produto de *knowledge work*, não de vendas/marketing de ponta a ponta.

---

## 8. Onde este mapa toca a retenção (link para a aposta)

A reconstrução sugere que, hoje, o Copilot entrega **muito bem** quando há:
- Inventário de documentos rico,
- CSM presente,
- Patrocínio executivo,
- Casos de uso bem conhecidos pelo cliente.

E entrega **mal** quando:
- O seat é self-serve,
- O cliente é pequeno,
- Não há templates prontos para o trabalho daquela persona,
- A primeira resposta útil demora.

A aposta de retenção vai ter que escolher: **consertar o produto para o self-serve** (SMB/Mid-Market sem CSM) ou **defender o que já funciona** (Enterprise com CSM, cuja queda recente em 2026Q1 é alarme vermelho). Essa decisão é do owner — este documento só mapeia o terreno.

---

## 9. Premissas declaradas (para questionar)

Recapitulando, para o reviewer saber o que é inferência vs. fato:

1. **Modelo é via LLM de terceiro, não próprio.** (inferência, consistente com estágio/tamanho)
2. **Existem integrações embedded dentro de SharePoint/Teams/Slack.** (inferência de "incorporado ao fluxo de trabalho")
3. **Hoje não há métrica clara de "resposta aceita" / utilidade.** (inferência da ausência na EDA — pode existir e não ter sido exportada)
4. **A queda do w12 Enterprise entre 2025Q4 e 2026Q1 é real** — mas a amostra é menor (56 vs 72 seats). Precisa confirmar se é ruído estatístico ou tendência.
5. **Shift está migrando GTM para cima.** (inferência da série de onboardings — Enterprise cresceu, SMB murchou)

Tudo acima é 🔶 até o owner confirmar ou corrigir.
