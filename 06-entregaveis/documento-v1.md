# Shift Copilot: onde a retenção é ganha ou perdida, e a única aposta

> RASCUNHO v1, em português para trabalho (a entrega final precisa estar em inglês, até 4 páginas). Números: `shift-copilot-case-data.xlsx` (extração de 2026-05-31), recalculados. Provas completas na planilha (abas indicadas); detalhe da aposta no protótipo e no design doc.

## 1. Diagnóstico (Diagnosis)

**Leitura em uma linha.** A retenção é um problema de Mid-Market e SMB, decidido nas três primeiras semanas de vida do seat, e o que separa os seats que ficam dos que saem é um ritmo recorrente de uso, não apenas o primeiro valor.

**Resposta direta: onde está a alavanca de retenção e onde ela não está.**

| | Onde | Prova (Mid-Market, salvo indicação) |
|---|---|---|
| **ESTÁ** | No **ritmo de uso nas semanas 2 e 3** (mais de 10 ações por semana), nos seats de Mid-Market | Com ritmo, 91% dos seats estão ativos na semana 8; sem ritmo, 18%. 203 dos 216 seats perdidos nunca chegaram ao ritmo; 69% saem em até 3 semanas |
| **NÃO ESTÁ** | No **primeiro valor (FV@D7) sozinho**: é só a porta de entrada | Sem ritmo, 15% com FV e 19% sem FV continuam ativos; 45% dos seats com FV chegam ao ritmo, contra 14% sem FV |
| **NÃO ESTÁ** | Em **cobertura humana** (CSM, sponsor), amplitude de features, persona, pedidos visíveis de features | CSM: 37% ativos com contra 39% sem; sponsor sofre seleção (só 41 seats) |
| **NÃO ESTÁ (hoje)** | Em **Enterprise**: o problema dele é expansão, não retenção | 73% de survival, nenhum logo em risco, só 8% dos seats saem em 4 semanas |
| **PESA EM SEGUNDA ORDEM** | **Qualidade das respostas** | 21% contra 47% de retenção na semana 8 (seats que reportaram resposta errada); associação, não causa provada |

**Onde está o vazamento.** Dos 999 seats onboarded, 466 estão ativos e 533 foram perdidos; 82% das perdas são de Mid-Market (216) e SMB (223). O Enterprise perde 94 seats e mantém 73%: a pergunta dele é expansão, não retenção. Em Mid-Market, 43% dos seats perdidos saem na primeira semana, 69% em até três e 91% em até oito; depois da semana 8 a curva se achata (38% retidos na semana 8, cerca de 30% na semana 24).

**O que move os números: o ritmo de uso.** Seats de Mid-Market observados por pelo menos oito semanas (n=310):

| Seats que… | Seats | Ativos na semana 8 |
|---|---|---|
| chegaram ao ritmo (mais de 10 ações por semana) | 87 | 91% |
| não chegaram | 223 | 18% |

Entre os que nunca chegaram ao ritmo, o primeiro valor até o dia 7 (FV@D7) não faz diferença (15% com FV e 19% sem continuam ativos). O FV é uma porta de entrada: 45% dos seats com FV chegam ao ritmo, contra 14% sem FV. Dos 216 seats MM perdidos, 203 nunca chegaram ao ritmo (121 sem FV, 82 com).

**O que não move.** Cobertura de CSM (37% ativos com CSM contra 39% sem), amplitude de features usadas e persona. Os pedidos mais visíveis (write-back no Salesforce, exportação em massa) vêm de contas saudáveis ou são conveniência. **O que pesa, em segunda ordem: a qualidade.** Os seats MM que reportaram resposta errada (35% dos observados por 8+ semanas) retêm 21% na semana 8 contra 47%, e só 20% deles chegam ao ritmo contra 32%. É associação, e parte é consequência (quem vai sair tende a reclamar). Aba "Sinais".

**Sintoma e causa.** FV baixo (50%), logos em risco (16 de 30) e reclamações de qualidade (40% dos seats) são sintomas; a causa mais próxima é que o seat nunca forma um padrão recorrente de uso. Ressalva: não há série semanal por seat, e a média de ações é em parte consequência de ficar. Trato o ritmo como associação forte e a parcela causal como premissa explícita.

## 2. Onde vou focar (Where you will focus)

**Por que este problema, e por que Mid-Market.** Foi a decisão mais difícil do caso: o SMB é o segmento mais doente por seat. Comparei os três com os mesmos critérios (aba "Escolha de segmento", com todas as provas):

| | Mid-Market | SMB | Enterprise |
|---|---|---|---|
| Retenção na semana 8 | 38,4% | 27,2% | 77,9% |
| Perdas nas 4 primeiras semanas | 69% | 83% | 31% |
| Seats novos por mês (6 meses) | 21,5, estável | 9,2, caindo (4 em maio) | 33,2 (65 em maio) |
| MRR atual em logos em risco | R$ 35,1 mil (54%) | R$ 21,6 mil (71%) | zero |
| **Perda esperada por coorte de 90 dias, sem a aposta** | **39 seats (R$ 85 mil/ano)** | 20 seats (R$ 34 mil) | 22 seats (R$ 64 mil) |

*Perda esperada = seats novos em 90 dias (64, 28, 100) × (1 − retenção na semana 8), a preço de lista (R$ 180, 140 e 240 por seat por mês).*

**O que favorece o SMB, e por que não basta.** Pior survival (25% contra 38%), saída mais cedo (mediana de 1 semana ativa contra 2), 63% de perda precoce sem CSM contra 48%, 43% de vazamento de MRR e 17 dos 18 logos cancelados. Mas a aposta age sobre os seats que ainda vão entrar, e o SMB entra pouco e cada vez menos (28 em 90 dias; 13 a 17 olhando só os últimos meses): em 2 a 3 semanas a leitura seria de uns 5 seats, contra uns 15 em MM. Os logos novos caíram de 44 para 23 e para 5 por semestre, por causa desconhecida (pergunta para o live: decisão comercial ou resultado da retenção?). O dinheiro ainda protegível é o de MM (R$ 65,0 mil contra R$ 30,2 mil de MRR). O mecanismo de saída precoce é o mesmo nos dois (86% dos perdidos nunca passaram de seis ações por semana), então o aprendizado é reaproveitável em SMB (hipótese: contas de 4 seats contra 11,7).

**Por que não Enterprise.** Tem 52% do MRR, mas hoje a retenção não é o problema dele: 73% de survival, nenhum logo em risco, CSM em 64% dos logos, sponsor em 86% dos seats, só 8% dos seats saem em 4 semanas e o FV pesa pouco (+0,6 ponto se for a 70%). Com a mesma aposta, o ganho em seats seria parecido (2,0 contra 2,3 por coorte), mas sobre uma base em que a causalidade é menos plausível: seats sem ritmo ainda ficam 58% (18% em MM), então outros fatores os seguram. A pergunta de Enterprise é expansão. Sinal a monitorar: coortes de 2026T1 mais fracas nas semanas 8 e 12 (63% e 61% contra ~85% e 82%; amostras pequenas).

**Onde o impacto cai.** Sem a aposta, MM deve perder cerca de 39 dos 64 seats que entram a cada 90 dias, o maior volume futuro de perda entre os segmentos. Os seats em risco são identificáveis (97 com FV e sem ritmo, 85% saem).

**A aposta.** *Uma primeira rotina que nasce na primeira sessão, volta com o consentimento do usuário e se espalha pela conta.* Para seats de MM recém-onboarded, a mudança de comportamento é passar do uso pontual para uma rotina semanal (mais de 10 ações por semana até o fim da semana 3), em três módulos, com uma regra: o Copilot só age quando o usuário diz sim. (1) **Primeira rotina:** tarefa guiada por função, recorrente por natureza (resumo semanal, preparação de reunião), construída sobre material do próprio usuário e sem tarefas de alto risco no começo; o resultado declara em que se baseou, e o usuário pode conferir a fonte ou marcar "isso está errado" com um clique. Ao final, o Copilot sugere agendar a tarefa (dia e horário propostos), mas só agenda se o usuário aceitar. (2) **Retorno com consentimento:** nos dias 2 a 10, convites que propõem uma ação concreta ("Quer que eu prepare seu resumo?"); o produto só executa após um toque. (3) **Recap e time:** o recap semanal é a saída da rotina agendada, e a rotina de um seat pode virar ponto de partida de um clique para colegas. Detalhe das telas no protótipo.

**O que vai primeiro.** Três itens inegociáveis. (1) A rotina da primeira sessão: sem uma tarefa recorrente agendada não há o que trazer o seat de volta (203 dos 216 seats perdidos nunca chegaram ao ritmo). (2) Os convites de retorno por tempo, com consentimento: a janela é de dias (55% dos seats com FV e sem ritmo que saem já saíram em 2 semanas). (3) O recap como saída da rotina: é a recompensa visível que dá motivo para mantê-la e custa pouco. Adio os convites por evento: seguro porque os convites por tempo cobrem a mesma janela sem integração de calendário ou e-mail. Adio a biblioteca do time: segura porque a rotina entrega valor a um seat sozinho, e o efeito de equipe é só associação. Ficam fora também memória (sem evidência independente), integrações com Slack ou extensão (pesadas) e qualquer ação do agente sem comando do usuário, inclusive envio automático a terceiros: a rotina prepara e quem envia é o usuário (em MM a qualidade pesa, e o consentimento mantém o controle com o usuário).

**A conta de impacto.** Métrica de resultado: *retenção na semana 8 dos seats de MM recém-onboarded* (parcela dos seats onboarded na janela ainda ativa, com uso nos últimos 21 dias, 56 dias após o onboarding). Linha de base: 38,4% (310 seats observados por 8+ semanas; a tabela de coortes dá 37,6%).
- Seats novos de MM em 90 dias: 64 (média de seis meses). Parcela com ritmo até a semana 3: 28%; caso base +10 pontos.
- Retenção na semana 8: 91% com ritmo e 18% sem, então cada ponto de ritmo soma 0,73 ponto de retenção. Parcela causal assumida: 50%.
- Caso base: +10 × 0,73 × 50% = +3,6 pontos (38,4% para 42,0%) = +2,3 seats por coorte. Empresa: ~192 seats novos em 90 dias, retenção combinada de 57,3%, +1,2 ponto.
- Receita: R$ 180 por mês, R$ 2.160 por ano, × 0,84 de persistência entre as semanas 8 e 24 (premissa) ≈ R$ 1,8 mil por seat salvo.

| Cenário | Ritmo | Parcela causal | Retenção (MM) | Seats | Receita/ano | % da perda esperada |
|---|---|---|---|---|---|---|
| Conservador | +5 | 50% | +1,8 pts | +1,2 | R$ 2,1 mil | 3% |
| Base | +10 | 50% | +3,6 pts | +2,3 | R$ 4,2 mil | 6% |
| Otimista | +15 | 100% | +10,9 pts | +7,0 | R$ 12,7 mil | 18% |

*Por que estas premissas:* +10 pontos leva o ritmo de 28% a 38%, abaixo do que os seats MM com FV já têm (45%) e do Enterprise (49%). A parcela causal de 50% é o ponto médio entre "o ritmo só acompanha quem já ia ficar" e "o ritmo causa a retenção"; sem experimento, fica editável até o piloto. Cálculo e premissas editáveis no modelo da planilha.

**Indicador antecedente.** Parcela de seats novos de MM que chegam ao ritmo (mais de 10 ações por semana) até o fim da semana 3. Hoje: 29% (proxy; falta instrumentar a série semanal). Meta: 39%, o mesmo aumento de 10 pontos do caso base. Secundário: taxa de aceite dos convites (sem linha de base). Com ~15 seats a cada três semanas, a leitura é de direção.

**Métricas de contrapeso.** Cada uma protege algo diferente; cada limite é um recuo de cerca de 5 pontos, a calibrar no piloto (com 64 a 100 seats por coorte, poucos pontos podem ser ruído).

| Contrapeso | Hoje | Recuar se |
|---|---|---|
| FV@D7 em MM (protege a entrada) | 50% | abaixo de 45% |
| Retenção na semana 8 de quem já está no ritmo | 91% | abaixo de 85% |
| Seats que reportam resposta errada (protege a confiança na rotina) | 40% | acima de 45% |
| Resultados marcados como "isso está errado", por resultado entregue (instrumentação nova do botão) | não medido | definir após 2 semanas de dados |
| Silenciamento ou opt-out dos convites (custo próprio da aposta) | não medido | definir após o piloto |

## 3. O que decidi NÃO perseguir (What I decided NOT to pursue)

**SMB como segmento principal.** É o pior por seat, e escolher MM foi a decisão mais difícil (evidências na seção 2). Deixo de lado porque a entrada está em colapso (35 seats por mês em março de 2025, 4 em maio de 2026), um sinal de 2 a 3 semanas é ilegível e a causa da queda é desconhecida. O mecanismo da rotina se transfere se as primeiras coortes funcionarem (hipótese, com contas de 4 seats); eu voltaria a isso quando o live esclarecer se SMB está sendo despriorizado de propósito.

**Qualidade das respostas e citações de fonte.** É o concorrente mais forte da aposta: os seats MM que reportaram resposta errada retêm 21% na semana 8 contra 47% (35% dos seats observados), e 11 contas pedem citações. Deixo de lado como alavanca principal por três razões. A causalidade é incerta: quem vai sair tende a reclamar, e a taxa de reclamação não é maior entre os seats com ritmo (35% contra 42%), então usar mais não gera mais reclamação. O ganho por ponto é menor: reduzir em 10 pontos a parcela que reclama, com 50% de causalidade, soma cerca de 1,3 ponto de retenção, contra 3,6 do ritmo no caso base. E a correção estrutural (recuperação e calibração) é grande demais para a primeira versão. Dentro da aposta, trato o risco com custo baixo: tarefa ancorada no material do usuário, escopo declarado, "conferir fonte" e "isso está errado" em um clique, e nada enviado a terceiros sem o usuário. Não prometo citações por trecho, que exigiriam capacidade nova. Fica como métrica de contrapeso; ultrapassar o limite a reabre.

**Cobertura humana: mais CSMs ou um programa de sponsor executivo.** Seats com sponsor ficam 56% contra 36% em MM, mas só 41 têm um e começam melhor (FV 61% contra 49%; 12,7 contra 7,0 ações por semana), o que indica seleção. Seats com CSM não retêm melhor (37% contra 39%). Não escala na economia de MM (CAC de R$ 6 mil por logo). A aposta transforma em produto o que um sponsor faz (um ritual recorrente e um dono visível) em vez de contratá-lo.
