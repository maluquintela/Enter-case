# Enter Case — Brain

Repositório de contexto do case de produto. Todo o contexto do case vive aqui para que qualquer sessão (humana ou de IA) comece sabendo onde estamos.

## Como trabalhar aqui
- Leia este arquivo primeiro, depois `04-decisoes/` e `05-hipoteses-riscos/`.
- Toda afirmação com número ou fato externo deve ter fonte (ver `03-dados/`).
- Decisões relevantes vão para `04-decisoes/` (o quê, por quê, alternativas descartadas).
- Notas soltas vão para `inbox/`; organize-as depois.
- Não invente dados: marque como **hipótese** em `05-hipoteses-riscos/`.

## O case
Case de **Product Manager** do processo seletivo da **Enter**, sobre a **Shift** (IA enterprise brasileira, Series B, ~140 pessoas). Você é dona(o) de **retenção do Shift Copilot** e prepara materiais para uma working session de 60 min com fundadores e Head of Product.
- **Entregáveis:** (1) documento de até 4 páginas — Diagnosis → Where you will focus → What you decided NOT to pursue; (2) protótipo da aposta + design doc de 1 página; (3) planilha com análise + modelo de impacto de 90 dias em fórmulas.
- **Prazo:** 1 semana após receber o briefing, por e-mail para vaz@getenter.ai. **Idioma dos entregáveis: inglês.** Esforço: ~8h.
- **Detalhes completos:** `00-briefing/briefing.md` (PDF original em `00-briefing/`).
- **Plano de etapas:** `plano-de-etapas.md`.

## Regra de ouro de colaboração
**O usuário decide.** A IA planeja, levanta dados, organiza contexto e dá sparring, mas não escolhe o problema, a aposta, nem o que despriorizar. Decisões ficam marcadas como 🔶 e são registradas em `04-decisoes/` só quando o usuário decide.

## Status atual (2026-12-14)
- Briefing, plano, EDA (`03-dados/eda-inicial.md`) e dados (`03-dados/shift-copilot-case-data.xlsx`) no repo. Página-guia dos 8 passos de Product Sense: `06-entregaveis/estrutura-do-case.html`.
- **Decidido pelo usuário:** foco em retenção de seats; **segmento Mid-Market (mudou de SMB em 2026-12-14)**; **hipótese priorizada: H-B (ritmo de uso nas semanas 2–3)**, com o primeiro valor como etapa inicial da solução. Ver `04-decisoes/2026-12-14-foco-muda-para-mm.md` e `04-decisoes/2026-12-14-hipotese-b-ritmo-de-uso-mm.md`.
- **Em andamento:** passo 5 (brainstorm de soluções para a H-B em MM) → passo 6 (escolher 1 solução, decisão do usuário). Ver `05-hipoteses-riscos/hipoteses-e-solucoes.md` (histórico SMB, 24 ideias) e `05-hipoteses-riscos/analise-cadencia-e-fv.md`.
- Scripts das análises: `03-dados/analises/`.

## Perguntas em aberto
- Data em que o briefing foi recebido (calendário dos 7 dias).
- Ambiguidades do briefing a enviar para vaz@getenter.ai (ver Etapa 0 do plano).

## Mapa de pastas
| Pasta | Conteúdo |
|---|---|
| `00-briefing/` | enunciado, prazos, critérios, restrições |
| `01-empresa-mercado/` | contexto da empresa, concorrentes, pesquisas |
| `02-usuarios/` | personas, entrevistas, dores, JTBD |
| `03-dados/` | números, métricas, premissas (com fonte) |
| `04-decisoes/` | log de decisões |
| `05-hipoteses-riscos/` | suposições vs. validado, riscos |
| `06-entregaveis/` | rascunhos e versões finais |
| `inbox/` | anotações soltas |

## Contexto já acumulado
- Leitura do produto, vendas, CSM e segmentos: `01-empresa-mercado/contexto-produto-vendas-segmentos.md`
- Plano priorizado: `plano-de-acao.md` · Plano por etapas: `plano-de-etapas.md`
- Hipóteses e brainstorm: `05-hipoteses-riscos/hipoteses-e-solucoes.md`

- Referências de hábito/retenção: `01-empresa-mercado/referencias-retencao-habito.md` · Skill do projeto: `.claude/skills/habit-retention-playbook/SKILL.md`
- Documento em rascunho: `06-entregaveis/documento-v0.md` (trabalho em português por decisão do usuário; a entrega final deve estar em inglês; versão inicial em inglês: `documento-v0-en.md`).
- Versão enxuta do documento: `06-entregaveis/documento-v1.md` (v0 completo preservado). Plano da planilha: `06-entregaveis/planilha-plano-de-abas.md`. Protótipo e design doc: `06-entregaveis/prototipo-e-design-doc-v0.md`.
