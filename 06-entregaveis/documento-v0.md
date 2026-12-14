> SUBSTITUÍDO pelo `documento-v1.md`. Atenção: as frases sobre o efeito pequeno da qualidade foram corrigidas na v1 (ver `05-hipoteses-riscos/correcao-efeito-qualidade-mm.md`).

# Shift Copilot: onde a retenção é ganha ou perdida, e a única aposta

> RASCUNHO v0, em português para trabalho (a entrega final precisa estar em inglês; versão inicial em inglês: `documento-v0-en.md`). Números: `shift-copilot-case-data.xlsx` (extração de 2026-05-31), recalculados; scripts em `03-dados/analises/`.

## 1. Diagnóstico (Diagnosis)

**Leitura em uma linha.** A retenção é um problema de Mid-Market e SMB, decidido nas três primeiras semanas de vida do seat, e o que separa os seats que ficam dos que saem é um ritmo recorrente de uso, não apenas o primeiro valor.

**Onde está o vazamento.** Dos 999 seats onboarded, 466 estão ativos e 533 foram perdidos. 82% das perdas são de Mid-Market (216) e SMB (223). O Enterprise perde 94 seats e mantém 73%: a pergunta dele é expansão, não retenção. Em Mid-Market, 43% dos seats perdidos saem na primeira semana, 69% em até três semanas e 91% em até oito; depois da semana 8 a curva se achata (38% retidos na semana 8 e cerca de 30% na semana 24).

**O que move os números: o ritmo de uso.** Seats de Mid-Market observados por pelo menos oito semanas (n=310):

| Seats que… | Seats | Ainda ativos na semana 8 |
|---|---|---|
| chegaram ao ritmo (mais de 10 ações por semana) | 87 | 91% |
| não chegaram | 223 | 18% |

Entre os seats que nunca chegaram ao ritmo, o primeiro valor até o dia 7 (FV@D7) não faz diferença: 15% com FV e 19% sem FV continuam ativos. O FV é uma porta de entrada, não uma causa: 45% dos seats com FV chegam ao ritmo, contra 14% sem FV. Dos 216 seats MM perdidos, 203 nunca chegaram ao ritmo (121 sem FV e 82 com FV).

**O que não move os números.** Cobertura de CSM (37% dos seats cobertos ativos contra 39% dos não cobertos). Amplitude de features usadas, depois de controlar o ritmo. Persona (o ritmo varia de 17% a 36%, em grupos de 42 a 56 seats). Reclamações de qualidade pesam pouco (43% contra 49% ativos, com o mesmo status de FV). As funcionalidades mais pedidas (write-back no Salesforce, exportação em massa) vêm de contas saudáveis ou são pedidos de conveniência.

**Sintoma e causa.** FV baixo (50% dos seats MM), logos em risco (16 de 30) e reclamações de qualidade (40% dos seats) são sintomas. A causa mais próxima é que o seat nunca forma um padrão recorrente de uso. Ressalva: os dados não têm série semanal por seat, e a média de ações por semana é em parte consequência de ficar (quem fica acumula ações). Trato o ritmo como uma associação forte e coloco a parcela causal no modelo como premissa explícita.

## 2. Onde vou focar (Where you will focus)

**Por que este problema, e por que Mid-Market.** Esta foi a decisão mais difícil do caso: o SMB é o segmento mais doente por seat. Comparei os três segmentos com os mesmos critérios, e o Mid-Market é onde a perda futura é maior, mais mensurável e mais recuperável.

| | Mid-Market | SMB | Enterprise |
|---|---|---|---|
| Seats onboarded / perdidos | 350 / 216 | 296 / 223 | 353 / 94 |
| Retenção na semana 8 | 38,4% | 27,2% | 77,9% |
| Perdas nas 4 primeiras semanas | 69% | 83% | 31% |
| Seats novos por mês (últimos 6 meses) | 21,5, estável | 9,2, caindo (4 em maio) | 33,2 (65 em maio) |
| Logos novos por semestre | 10 → 11 → 9 | 44 → 23 → 5 | 2 → 6 → 6 |
| Seats novos esperados em 90 dias | 64 | 28 | 100 |
| MRR atual (parcela da empresa) | R$ 65,0 mil (33%) | R$ 30,2 mil (15%) | R$ 103,9 mil (52%) |
| MRR atual em logos em risco | R$ 35,1 mil (54%) | R$ 21,6 mil (71%) | zero |
| Vazamento de MRR contra o contratado | 20% | 43% | 7,5% |
| Logos com CSM | 40% | 10% | 64% |
| Ativos com FV contra sem FV | 47% contra 30% (+17,2 pts) | 32% contra 17% (+15,5) | 78% contra 65% (+12,8) |
| Seats onboarded por logo | 11,7 | 4,1 | 25 |
| **Perda esperada por coorte de 90 dias, sem a aposta** | **39 seats (R$ 85 mil por ano)** | 20 seats (R$ 34 mil) | 22 seats (R$ 64 mil) |

*A última linha é entrada × (1 − retenção na semana 8), a preço de lista por seat (R$ 180, R$ 140 e R$ 240 por mês, por 12 meses).*

**O que favorece o SMB, e por que não basta.** Pior survival (25% contra 38%), saída mais cedo (mediana de 1 semana ativa contra 2), perda precoce sem CSM de 63% contra 48%, vazamento de MRR de 43% (R$ 23,1 mil perdidos contra R$ 16,6 mil em MM) e 17 dos 18 logos cancelados. Mas a aposta age sobre os seats que ainda vão entrar, e o SMB entra pouco e cada vez menos (28 em 90 dias pela média de seis meses, 13 a 17 olhando só os dois ou três últimos meses). Em duas a três semanas a leitura seria de uns 5 seats, contra uns 15 em MM. A queda de logos novos tem causa desconhecida (pergunta para o live: decisão comercial ou resultado da retenção ruim?). E o dinheiro que ainda dá para proteger é o de MM: R$ 65,0 mil contra R$ 30,2 mil, com 9 logos de MM em risco renovando em até 180 dias (R$ 24,5 mil). O mecanismo de saída precoce é o mesmo nos dois (86% dos seats perdidos nunca passaram de seis ações por semana), então o que for aprendido em MM é reaproveitável em SMB (hipótese: as contas de SMB têm 4 seats, não 11,7).

**Por que não Enterprise.** É onde está o dinheiro (52% do MRR), mas hoje a retenção não é o problema dele: 73% de survival, 78% de retenção na semana 8, nenhum logo em risco, CSM em 64% dos logos e sponsor em 86% dos seats. Só 8% dos seats saem nas quatro primeiras semanas, e o FV pesa pouco (simulado a 70%, soma 0,6 ponto). Com a mesma aposta, o ganho em seats seria parecido com o de MM (cerca de 2,0 contra 2,3 por coorte, por causa da entrada de 100 seats), mas sobre uma base em que a causalidade é a menos plausível: seats sem ritmo ainda ficam 58% em Enterprise (18% em MM), o que indica que outros fatores seguram esses seats. A pergunta de Enterprise é expansão (o Feature Y é pedido por 9 contas saudáveis). Um sinal a monitorar: as coortes de 2026T1 estão mais fracas nas semanas 8 e 12 (63% e 61% contra uns 85% e 82%; amostras pequenas, 81 e 56 seats).

**Onde o impacto cai.** Sem a aposta, o Mid-Market deve perder cerca de 39 dos 64 seats que entram a cada 90 dias (R$ 85 mil por ano a preço de lista), o maior volume futuro de perda entre os três segmentos. Os seats em risco já estão identificados (97 seats com FV e sem ritmo, dos quais 85% saem).

**A aposta.** *Uma primeira rotina que nasce na primeira sessão, volta com o consentimento do usuário e se espalha pela conta.* Para seats de Mid-Market recém-onboarded, nas três primeiras semanas, a mudança de comportamento é passar do uso pontual para uma rotina semanal (mais de 10 ações por semana até o fim da semana 3). Sete partes, uma regra: o Copilot só age quando o usuário diz sim.
1. Primeira tarefa guiada por função, em vez da tela em branco.
2. Essa tarefa é escolhida porque o trabalho a repete (resumo semanal, preparação de reunião).
3. Um clique para agendá-la ("toda segunda, 9h").
4. Convites de retorno nos dias 2 a 10 que propõem uma ação concreta ("Quer que eu prepare seu resumo?"); o produto só executa depois de um toque.
5. Convites por evento, como uma reunião próxima.
6. Um recap semanal, entregue pela rotina que o usuário agendou.
7. Uma biblioteca do time, em que a rotina de um seat vira um ponto de partida de um clique para os colegas.

**O que vai primeiro.** Três itens que me recuso a cortar. (1) A rotina da primeira sessão (partes 1 a 3): sem uma tarefa recorrente já agendada, não há o que trazer o seat de volta, e 203 dos 216 seats MM perdidos nunca chegaram ao ritmo. (2) Os convites de retorno por tempo, com consentimento (parte 4): a janela é de dias (55% dos seats com FV e sem ritmo que saem já saíram em até 2 semanas), então esperar a primeira execução agendada chega tarde. (3) O recap semanal como saída da rotina agendada (parte 6): é a recompensa visível que dá motivo para manter a rotina e custa pouco depois que as rotinas existem. Adio os convites por evento (parte 5): é seguro porque os convites por tempo cobrem a mesma janela sem integração de calendário ou e-mail, e eu mediria a taxa de aceite antes de investir nela. Adio a biblioteca do time (parte 7): é seguro porque a rotina entrega valor a um seat sozinho, e a evidência de efeito de equipe é a mais fraca (associação entre seats da mesma conta, sem separar influência de características da conta); reavalio com os dados da primeira coorte. Ficam fora também: memória (sem evidência independente de efeito), integrações com Slack ou extensão (pesadas para uma primeira versão) e qualquer ação do agente sem comando do usuário (princípio de produto: em MM a qualidade das respostas pesa, e o consentimento mantém o controle com o usuário).

**A conta de impacto.** Métrica de resultado: *retenção na semana 8 dos seats de Mid-Market recém-onboarded*, ou seja, a parcela dos seats onboarded na janela que ainda está ativa (usou o produto nos últimos 21 dias) 56 dias depois do onboarding. Linha de base de 38,4% (seats observados por pelo menos 8 semanas, n=310; a tabela de coortes dá 37,6%).
- Seats novos de MM em 90 dias: 64 (21,5 por mês, média dos últimos seis meses; premissa).
- Parcela de seats que chegam ao ritmo até a semana 3: 28% hoje (proxy); +10 pontos no caso base (premissa).
- Retenção na semana 8: 91% com ritmo contra 18% sem, então cada ponto de ritmo soma 0,73 ponto de retenção.
- Parcela causal: 50% (premissa: o ritmo é em parte consequência).
- Caso base: +10 × 0,73 × 50% = +3,6 pontos: de 38,4% para 42,0%, ou +2,3 seats por coorte de 90 dias.
- Nível da empresa: cerca de 192 seats novos em 90 dias (Enterprise 100, MM 64, SMB 28), retenção combinada de 57,3% na semana 8; o caso base soma +1,2 ponto.
- Receita: R$ 180 por seat por mês, R$ 2.160 por ano, vezes 0,84 de persistência entre a semana 8 e a semana 24 (30,5% / 36,3%, premissa), cerca de R$ 1,8 mil por seat salvo.

| Cenário | Aumento de ritmo | Parcela causal | Retenção sem. 8 (MM) | Seats em 90 dias | Receita anual | Retenção combinada |
|---|---|---|---|---|---|---|
| Conservador | +5 pts | 50% | +1,8 pts | +1,2 | R$ 2,1 mil | +0,6 pts |
| Base | +10 pts | 50% | +3,6 pts | +2,3 | R$ 4,2 mil | +1,2 pts |
| Otimista | +15 pts | 100% | +10,9 pts | +7,0 | R$ 12,7 mil | +3,6 pts |

Leitura: o caso base recupera 6% da perda esperada de MM por coorte (o conservador, 3%; o otimista, 18%). Todas as entradas são editáveis no modelo: entrada de seats, ritmo-base, aumento, parcela causal, persistência e preço. 

**Por que estas premissas.** O aumento de 10 pontos leva o ritmo de 28% para 38%, abaixo do que os seats de MM com FV já alcançam hoje (45%) e do que o Enterprise alcança (49%); o cenário otimista (+15, 43%) continua abaixo do Enterprise. A parcela causal de 50% é o ponto médio entre "o ritmo só acompanha quem já ia ficar" (0%) e "o ritmo causa a retenção" (100%); sem experimento, não escolho um extremo e deixo a parcela editável até o piloto calibrá-la.

**Indicador antecedente.** Parcela de seats novos de MM que chegam ao ritmo (mais de 10 ações por semana) até o fim da semana 3. Hoje: 29% (proxy a partir da média de ações por semana de seats observados por pelo menos três semanas, n=333; é preciso instrumentar a série semanal). Meta: 39%, o mesmo aumento de 10 pontos do caso base sobre os 29% de hoje. Secundário: taxa de aceite dos convites (sem linha de base, é novo). Com cerca de 15 seats a cada três semanas, a leitura é de direção, não estatística.

**Métricas de contrapeso.** Escolhi três protegidas por razões diferentes: o FV protege a entrada da aposta; a retenção de quem já está no ritmo (91%) é o que a aposta não pode degradar; e as reclamações de qualidade não podem subir quando o uso sobe (40% hoje). O convite é a quarta, porque o risco de spam é o custo próprio desta aposta. Cada limite é um recuo de cerca de cinco pontos sobre o valor de hoje, a calibrar com a variação normal observada no piloto (com 64 a 100 seats por coorte, variações de poucos pontos podem ser ruído).

| Contrapeso | Hoje | Recuar se |
|---|---|---|
| FV@D7, Mid-Market | 50% | abaixo de 45% |
| Retenção na semana 8 de seats que já estão no ritmo | 91% | abaixo de 85% |
| Seats que reportam resposta errada ou pouco confiável | 40% | acima de 45% |
| Taxa de silenciamento ou opt-out dos convites | não medida (novo) | definir após a linha de base do piloto |

## 3. O que decidi NÃO perseguir (What I decided NOT to pursue)

**SMB como segmento principal.** É o pior por seat, e escolher o Mid-Market foi a decisão mais difícil do caso (evidências na seção 2). Deixo de lado porque a entrada está em colapso (35 seats por mês em março de 2025, 4 em maio de 2026), um sinal de 2 a 3 semanas é ilegível e a causa da queda é desconhecida. O mecanismo da rotina se transfere para SMB se as primeiras coortes funcionarem (hipótese, com contas de 4 seats); eu voltaria a isso quando o live esclarecer se SMB está sendo despriorizado de propósito.

**Qualidade das respostas e citações de fonte.** Importa: 40% dos seats de Mid-Market reportaram resposta errada e 11 contas pedem citações. Deixo de lado como alavanca porque o efeito sobre o ritmo é pequeno (26% dos seats que reportam problema chegam ao ritmo contra 32%; 43% contra 49% ativos com o mesmo FV), a perda é mais tardia (29% das perdas deles caem nas semanas 4 a 8 contra 17%) e a correção (recuperação e calibração) é grande demais para a primeira versão. Fica como métrica de contrapeso com limite de recuo; ultrapassar o limite a reabre.

**Cobertura humana: mais CSMs ou um programa de sponsor executivo.** Seats com sponsor ficam 56% contra 36% em Mid-Market, mas só 41 seats têm um, e eles começam melhor (FV 61% contra 49%; 12,7 contra 7,0 ações por semana), o que indica seleção. Seats cobertos por CSM não retêm melhor (37% contra 39%). Não escala na economia do Mid-Market (CAC de R$ 6 mil por logo). A aposta transforma em produto o que um sponsor faz (um ritual recorrente e um dono visível) em vez de contratá-lo.
