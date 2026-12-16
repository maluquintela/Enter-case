# Shift Copilot: onde a retenção é ganha ou perdida, e a única aposta

> RASCUNHO v1, em português para trabalho (a entrega final precisa estar em inglês, até 4 páginas). Números: `shift-copilot-case-data.xlsx` (extração de 2026-05-31), recalculados. Provas completas na planilha (abas indicadas); detalhe da aposta no protótipo e no design doc.

## 1. Diagnóstico (Diagnosis)

A alavanca da retenção está em Mid-Market, e é um ritmo de uso que precisa nascer nas semanas 2 e 3. O que está fora desse segmento e desse momento move pouco.

**Em qual segmento a perda é maior.** Dos 999 usuários que entraram no Copilot, 533 já saíram. Sem a aposta, Mid-Market deve perder cerca de 39 dos 64 usuários que entram a cada 90 dias (R$ 85 mil por ano), mais que SMB e Enterprise. O SMB perde mais em proporção, mas entram só 28 usuários por 90 dias. Em Enterprise, a retenção não é o problema.

![Perda esperada por segmento](grafico-perda-por-segmento.png)

*Cinza: usuários que entram a cada 90 dias. Azul: perda esperada em 90 dias, sem a aposta.*

**O que favorece o SMB, e por que não basta.** O SMB tem a pior retenção: ficam 25 em cada 100 usuários, contra 38 em Mid-Market. Mesmo assim, não é onde a aposta rende mais. Entram poucos usuários novos (28 a cada 90 dias, contra 64 em Mid-Market) e a entrada está em queda, por uma causa que desconheço. Com tão poucos, eu não leria resultado em 2 a 3 semanas. O que eu aprender em Mid-Market vale para o SMB.

**Por que não Enterprise.** Enterprise tem mais da metade da receita (52%), mas hoje a retenção não é o problema dele: ficam 73 em cada 100 usuários e nenhuma conta está em risco. A pergunta de Enterprise é como crescer a receita, não como reter.

**Qual comportamento e qual momento movem o número.** Em Mid-Market, o que separa quem fica de quem sai é o ritmo de uso: mais de 10 ações por semana. Entre os 310 usuários com 8 semanas ou mais, 91 em cada 100 dos 87 que criaram ritmo ainda usam o produto, contra 18 em cada 100 dos 223 que não criaram. Dos 216 que saíram, 203 nunca tiveram ritmo. O momento é curto: 69 em cada 100 saídas ocorrem em até 3 semanas e 91 em até 8, e depois disso a curva fica estável. Por isso o ritmo precisa nascer nas semanas 2 e 3. Um bom primeiro resultado não basta: 97 usuários o tiveram sem criar ritmo, e 85 em cada 100 deles saem. É onde a aposta age.

**O que é sintoma e o que é causa.** Os sintomas aparecem no painel: só 50 em cada 100 usuários de Mid-Market têm um bom primeiro resultado na primeira semana, 16 de 30 contas estão em risco e 40 em cada 100 usuários já reportaram uma resposta errada. A causa mais próxima é que o usuário não forma o hábito de uso. Ressalva: quem já ia ficar também usa mais, e não tenho o uso semanal de cada usuário para separar os dois. Por isso o modelo trata só metade do efeito do ritmo como causa (premissa de 50%, editável).

**Onde a alavanca não está.** Os fatores abaixo parecem ajudar, mas movem menos que o ritmo.

| Fator (usuários de Mid-Market) | Ficam, de cada 100, com o fator | Ficam, de cada 100, sem o fator | Leitura |
|---|---|---|---|
| Ritmo de uso, mais de 10 ações por semana (310 usuários) | 91 | 18 | Move o número: 73 pontos de diferença |
| Primeiro resultado útil, entre quem não criou ritmo (223) | 15 | 19 | Não segura sozinho; abre a porta (45 em cada 100 chegam ao ritmo, contra 14) |
| Gerente de sucesso (CSM) na conta (350) | 37 | 39 | Não move |
| Resposta errada reportada (310) | 21 | 47 | Move, mas é segunda ordem: 1,3 ponto de retenção, contra 3,6 do ritmo |

## 2. Onde vou focar (Where you will focus)

Imagine uma gerente de operações de uma empresa de Mid-Market que ganha acesso ao Copilot. Na primeira semana, ela testa o produto, pede um resumo e acha interessante. Depois a semana corre, o Copilot não faz parte de nenhuma tarefa dela e ela esquece de voltar. Ela não está sozinha: 7 em cada 10 saídas acontecem nas três primeiras semanas, e o que separa quem fica de quem sai é o hábito (usar o Copilot mais de 10 vezes por semana). Ficam 91 em cada 100 usuários de Mid-Market com o hábito, contra 18 em cada 100 sem ele. Sem mudar isso, Mid-Market deve perder cerca de 39 dos 64 usuários que entram a cada 90 dias (R$ 85 mil por ano). Por isso este é o problema que escolho: é onde mais se perde e é decidido logo no começo, quando o Copilot ainda pode agir na primeira sessão. Respostas erradas e falta de acompanhamento humano também pesam, mas movem menos a retenção (seção 3). A comparação entre os segmentos está abaixo (aba "Escolha de segmento", com todas as provas):

| | Mid-Market | SMB | Enterprise |
|---|---|---|---|
| Retenção na semana 8 | 38,4% | 27,2% | 77,9% |
| Perdas nas 4 primeiras semanas | 69% | 83% | 31% |
| Seats novos por mês (6 meses) | 21,5, estável | 9,2, caindo (4 em maio) | 33,2 (65 em maio) |
| MRR atual em logos em risco | R$ 35,1 mil (54%) | R$ 21,6 mil (71%) | zero |
| **Perda esperada por coorte de 90 dias, sem a aposta** | **39 seats (R$ 85 mil/ano)** | 20 seats (R$ 34 mil) | 22 seats (R$ 64 mil) |

*Perda esperada = usuários novos em 90 dias (64, 28 e 100) vezes a parcela que sai até a semana 8, ao preço de lista (R$ 180, 140 e 240 por usuário por mês).*

**Onde o impacto cai.** Sem a aposta, Mid-Market deve perder cerca de 39 dos 64 usuários que entram a cada 90 dias, o maior volume futuro de perda entre os segmentos. Dá para identificar quem está em risco: 97 usuários tiveram um bom primeiro resultado sem criar ritmo, e 85 em cada 100 desses saem.

Portanto, a aposta está nos usuários novos de Mid-Market. Hoje, o Copilot tem atritos para entrar na rotina de trabalho: cabe ao próprio usuário lembrar de abrir o produto e encaixá-lo no seu dia, e a gerente, ocupada, não encaixa. A aposta é inverter essa responsabilidade: o Copilot passa a se inserir, de forma proativa, na rotina do usuário, sem que ele precise fazer esse esforço, já a partir do primeiro uso. A mudança de comportamento que esperamos é que o usuário deixe de testar o Copilot uma vez e passe a usá-lo toda semana, de forma natural (mais de 10 ações por semana até a semana 3). Assim, o Copilot deixa de ser uma curiosidade da primeira semana e vira parte do trabalho dela.

**O que vai primeiro.** Três coisas são inegociáveis na primeira versão, e cada uma coloca o Copilot na rotina em um momento diferente. **(1) Sugestões na tela inicial.** Já no primeiro uso, em vez de uma tela em branco, o Copilot usa o contexto da empresa e do cargo para sugerir tarefas da rotina da gerente, como "Resuma as reclamações de qualidade do trimestre". **(2) Preparação para a agenda.** Com acesso ao calendário, o Copilot oferece preparar o material de cada compromisso do dia ("Prep me") e avisa uma hora antes: "Você tem uma reunião com o time X em 1 hora. Quer ajuda para se preparar?". **(3) Automações.** A gerente pede uma tarefa semanal, como "toda segunda, às 10h, me envie o material do meu trabalho da semana passada para o weekly", e o Copilot a executa e entrega o resultado em um novo chat. Juntas, as três cobrem o primeiro uso, o dia e a semana, e tiram do usuário o esforço de lembrar de abrir o Copilot.

**O que fica de fora.** São boas ideias dentro da aposta, mas não são a prioridade agora, e é seguro lançar sem elas. **Convites de retorno nos dias 2 a 10.** O aviso de uma hora antes chega quando o usuário precisa e já faz parte do calendário dele. Um convite solto não tem esse motivo, então entrega pouco valor. **Recap semanal.** As automações (3) já entregam o resultado da semana, no dia e na hora que o usuário escolheu. O recap só repetiria o mesmo conteúdo. **Biblioteca de rotinas do time.** A rotina já entrega valor a um usuário sozinho. O efeito de equipe só aparece como associação nos dados (41 usuários com patrocinador executivo, de apenas 4 contas), sem prova de que causa retenção.

**A conta de impacto.** A métrica de resultado (North Star) é a retenção na semana 8 dos usuários novos de Mid-Market: de cada 100 que entram, quantos ainda usam o Copilot 56 dias depois (com uso nos últimos 21 dias). Acompanho a curva inteira de retenção (dia 1, 7, 30…), mas a meta é este ponto, porque depois da semana 8 a curva fica estável. Hoje são 38 em cada 100.

| Semana | Todos os usuários novos | Com hábito | Sem hábito |
|---|---|---|---|
| Entrada | █████████████████████████ 100% | 100% | 100% |
| Semana 1 | ██████████████████ 73% | 96% | 64% |
| Semana 2 | ████████████████ 62% | 94% | 49% |
| Semana 3 | ██████████████ 55% | 94% | 39% |
| Semana 4 | ██████████████ 55% | 94% | 39% |
| Semana 6 | ███████████ 43% | 93% | 23% |
| Semana 8 | ██████████ 38%  ◄ a meta | 91% | 18% |
| Semana 12 | ████████ 34% | 90% | 15% |
| Semana 20 | ████████ 32% | 89% | 12% |

Rosa: todos os usuários novos de Mid-Market. Depois da semana 8 a curva praticamente para de cair. As duas colunas da direita separam quem criou o hábito (mais de 10 ações por semana) de quem não criou.

- Entrada: Mid-Market recebe 64 usuários novos a cada 90 dias. Hoje 28 em cada 100 criam o hábito (mais de 10 ações por semana) até a semana 3, e a meta eleva isso em 15 pontos (de 28 para 43 em cada 100).
- Ligação com a retenção: ficam 91 em cada 100 usuários com hábito e 18 em cada 100 sem, então cada ponto a mais de hábito soma 0,73 ponto de retenção. Estimo que 70% desse efeito seja causado pela aposta (premissa editável), porque as funções criam o hábito e não apenas o medem.
- Resultado: 15 × 0,73 × 70% = +7,7 pontos na semana 8 (de 38,4% para 46,1%), ou +4,9 usuários a cada 90 dias. Na empresa toda (cerca de 192 usuários novos a cada 90 dias), a retenção geral sobe 2,6 pontos (de 57,3%).
- Receita: cada usuário paga R$ 2.160 por ano, e cada usuário salvo vale cerca de R$ 1,8 mil depois de descontar quem ainda sai entre as semanas 8 e 24 (×0,84, premissa). A meta soma cerca de R$ 9 mil por ano a cada 90 dias (R$ 4,2 mil no caso base conservador).

| Cenário | Ritmo | Parcela causal | Retenção (MM) | Seats | Receita/ano | % da perda esperada |
|---|---|---|---|---|---|---|
| Conservador | +5 | 50% | +1,8 pts | +1,2 | R$ 2,1 mil | 3% |
| Base | +10 | 50% | +3,6 pts | +2,3 | R$ 4,2 mil | 6% |
| Otimista | +15 | 100% | +10,9 pts | +7,0 | R$ 12,7 mil | 18% |

*Por que estas premissas.* Subir 10 pontos leva o ritmo de 28% a 38%. É um alvo realista, porque está abaixo do que os usuários de Mid-Market com bom primeiro resultado já têm (45%) e do Enterprise (49%). A parcela de 50% fica no meio de dois extremos: "o ritmo só acompanha quem já ia ficar" (0%) e "o ritmo causa a retenção" (100%). Não tenho o uso semana a semana de cada usuário para medir isso. Um piloto que compare usuários com e sem a rotina troca esse palpite por um valor medido. Até lá, a premissa fica editável na planilha.

**Indicador antecedente.** É o que dá para ler nas três primeiras semanas, antes de saber quem ficou: a parcela de usuários novos de Mid-Market que chegam ao ritmo (mais de 10 ações por semana) até o fim da semana 3. Hoje são 29 em cada 100 (estimativa, porque falta instrumentar o uso semana a semana). A meta é 39 em cada 100, os mesmos 10 pontos do caso base. Com cerca de 15 usuários a cada três semanas, a leitura mostra a direção, sem precisão. Um indicador secundário é a taxa de aceite dos convites, que ainda não tem linha de base.

**Métricas de contrapeso.** Servem para saber quando recuar: cada uma protege algo que a aposta pode piorar. Cada limite equivale a um recuo de cerca de 5 pontos e será calibrado no piloto, porque com 64 a 100 usuários por grupo poucos pontos podem ser ruído.

| Contrapeso | Hoje | Recuar se |
|---|---|---|
| FV@D7 em MM (protege a entrada) | 50% | abaixo de 45% |
| Retenção na semana 8 de quem já está no ritmo | 91% | abaixo de 85% |
| Seats que reportam resposta errada (protege a confiança na rotina) | 40% | acima de 45% |
| Resultados marcados como "isso está errado", por resultado entregue (instrumentação nova do botão) | não medido | definir após 2 semanas de dados |
| Silenciamento ou opt-out dos convites (custo próprio da aposta) | não medido | definir após o piloto |

## 3. O que decidi NÃO perseguir (What I decided NOT to pursue)

**SMB como segmento principal.** O SMB foi minha primeira escolha, porque tem a pior retenção. Mas, olhando a porta de entrada, a história muda: em março de 2025 entravam 35 usuários novos por mês, e em maio de 2026 entraram 4. Com tão poucos, eu esperaria semanas por um sinal que mal se enxerga, e não sei por que a entrada despencou. Por isso deixo o SMB para depois. Se a rotina funcionar em Mid-Market, testo no SMB. Antes disso, quero saber na sessão ao vivo se o SMB está sendo despriorizado de propósito.

**Qualidade das respostas e citações de fonte.** É o rival mais forte da aposta. Entre os usuários de Mid-Market com 8 semanas ou mais, ficam 21 em cada 100 dos que reportaram uma resposta errada e 47 em cada 100 dos que não reportaram. Além disso, 11 contas pedem citações de fonte. Mesmo assim, deixo a qualidade em segundo lugar, por duas razões. Primeira, o ganho é menor: reduzir em 10 pontos a parcela que reclama soma cerca de 1,3 ponto de retenção (com 50% de causalidade), contra 3,6 da rotina no caso base. Segunda, corrigir a qualidade de verdade é grande demais para a primeira versão. No meio do caminho, faço o que é barato: a primeira tarefa usa o material do próprio usuário, o resultado diz em que se baseou, e o usuário confere a fonte ou marca "isso está errado" com um clique. Nada é enviado a terceiros sem o usuário. Não prometo citação por trecho, porque exigiria uma capacidade nova. Acompanho a qualidade com uma métrica de contrapeso, e se ela passar do limite, reabro a discussão.

**Cobertura humana: mais gerentes de sucesso (CSMs) ou um programa de patrocinador executivo (sponsor).** Parece a resposta óbvia: mais gente acompanhando. Usuários com sponsor ficam 56 em cada 100, contra 36 sem. Mas só 41 usuários têm um, e eles vêm de 4 contas, então não dá para separar o efeito do sponsor do efeito de contas que já eram engajadas. E o CSM não mudou nada: ficam 37 em cada 100 com CSM, contra 39 sem. Contratar também não escala em Mid-Market, onde conquistar um cliente já custa R$ 6 mil. Por isso, em vez de contratar, a aposta põe no produto o que um sponsor faz: um ritual recorrente com um dono visível.
