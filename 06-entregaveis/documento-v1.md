# Shift Copilot: onde a retenção é ganha ou perdida, e a única aposta

> RASCUNHO v1, em português para trabalho (a entrega final precisa estar em inglês, até 4 páginas). Números: `shift-copilot-case-data.xlsx` (extração de 2026-05-31), recalculados. Provas completas na planilha (abas indicadas); detalhe da aposta no protótipo e no design doc.

## 1. Diagnóstico (Diagnosis)

**Leitura em uma linha.** A retenção é um problema de Mid-Market e SMB, decidido nas três primeiras semanas de vida do seat, e o que separa os seats que ficam dos que saem é um ritmo recorrente de uso, não apenas o primeiro valor.

**Onde está a alavanca, e onde não está.**

Dos 999 usuários (seats) que entraram no Copilot, 533 já foram embora: 216 de 350 em Mid-Market, 223 de 296 em SMB e 94 de 353 em Enterprise.

**A alavanca é criar o hábito de uso nas primeiras semanas, em Mid-Market.** Olhei os 310 usuários de Mid-Market que entraram há pelo menos 8 semanas, tempo suficiente para saber se ficaram. Chamo de "ritmo" usar o Copilot mais de 10 vezes por semana. Só 87 deles (3 em cada 10) chegaram a esse ritmo, e 9 em cada 10 desses ainda usam o produto. Os outros 223 (7 em cada 10) não chegaram, e só 2 em cada 10 ainda usam. Dos 216 usuários de Mid-Market que saíram, 203 nunca tiveram esse ritmo, e 7 em cada 10 foram embora nas três primeiras semanas. Por isso a janela para agir é curta.

**Ela não está** no primeiro resultado útil por si só (ele abre a porta para o hábito, mas não segura o usuário), no acompanhamento humano (CSM ou sponsor) nem em Enterprise, onde a retenção não é o grande problema (73 em cada 100 usuários ficam e nenhuma conta está em risco de cancelar). O porquê está logo abaixo.

**Sintoma e causa: o que impulsiona a retenção e o que só parece impulsioná-la.**

**Os sintomas** são o que aparece no painel: só 50 em cada 100 usuários de Mid-Market têm um bom primeiro resultado na primeira semana, 16 de 30 contas estão em risco e 40 em cada 100 usuários já reportaram uma resposta errada. **A causa** mais próxima é que o usuário nunca forma o hábito de uso (o ritmo). Ressalva: quem já ia ficar também usa mais, e não tenho a série semanal de cada usuário para separar os dois. Por isso, no modelo, só metade do efeito do ritmo é tratada como causa (premissa de 50%, editável até um piloto).

**O que parece impulsionar a retenção, mas não é a alavanca por si só:**

- **Um primeiro resultado útil na primeira semana (o "primeiro valor", FV).** Parece uma alavanca porque quem teve esse primeiro resultado fica mais: entre os 350 usuários de Mid-Market, 47 em cada 100 ainda usam o produto, contra 30 em cada 100 de quem não teve. Mas ele sozinho não segura ninguém: entre os 223 usuários que nunca criaram o hábito, ficam 15 em cada 100 dos 88 que tiveram o primeiro resultado e 19 em cada 100 dos 135 que não tiveram. O que ele faz é abrir a porta: 45 em cada 100 de quem teve chegam ao hábito, contra 14 em cada 100 de quem não teve. Por isso é a primeira parte da aposta, e não o que mantém o usuário.
- **Um gerente de sucesso (CSM) acompanhando a conta.** Parece ajudar porque é o que a empresa já faz para reter. Mas não muda nada: ficam 37 em cada 100 entre os 126 usuários com CSM e 39 em cada 100 entre os 224 sem.
- **Um patrocinador executivo (sponsor) na conta.** Parece ajudar porque ficam 56 em cada 100 usuários com sponsor, contra 36 em cada 100 sem. Os dados não dizem se o sponsor causa isso: os 41 usuários vêm de só 4 contas, e a diferença passa toda pelo ritmo (56 em cada 100 chegam ao ritmo, contra 26 sem). O sponsor pode ser um caminho para o ritmo, mas não é a alavanca da aposta, porque não escala em Mid-Market.
- **Respostas erradas do Copilot.** Impactam a retenção: entre os 310 usuários com 8 semanas ou mais, ficam 21 em cada 100 dos que reportaram uma resposta errada, contra 47 em cada 100 dos que não reportaram. Mesmo assim, é uma prioridade de segunda ordem, porque o impacto é menor que o da criação de rotina: reduzir em 10 pontos a parcela que reclama soma cerca de 1,3 ponto de retenção, contra 3,6 do ritmo no caso base. Vigio com um contrapeso.
- **Quantas funções o usuário experimenta e qual é o cargo dele.** Não mudam o resultado.

**O vazamento está nas três primeiras semanas.** Mid-Market e SMB concentram 82 em cada 100 das perdas (439 de 533). Em Mid-Market, 43 em cada 100 dos usuários que saíram foram embora na primeira semana, 69 em até três semanas e 91 em até oito. Depois da semana 8 a curva fica estável: 38 em cada 100 usuários ainda usam o produto na semana 8, e cerca de 30 em cada 100 na semana 24.

**O ritmo separa quem fica de quem sai.** A tabela abaixo usa os 310 usuários de Mid-Market com pelo menos 8 semanas de uso. Usuários mais novos ficam de fora, porque ainda estão ativos só por serem novos.

| Seats MM com 8+ semanas (n = 310), por ritmo de uso | Seats | Ativos na semana 8 |
|---|---|---|
| chegaram ao ritmo (mais de 10 ações por semana) | 87 | 91% |
| não chegaram | 223 | 18% |

## 2. Onde vou focar (Where you will focus)

**Por que este problema, e por que Mid-Market.** O problema é a perda de usuários nas primeiras semanas, e o segmento é Mid-Market. Foi a decisão mais difícil do caso, porque o SMB perde mais usuários em proporção. Comparei os três segmentos com os mesmos critérios (aba "Escolha de segmento", com todas as provas):

| | Mid-Market | SMB | Enterprise |
|---|---|---|---|
| Retenção na semana 8 | 38,4% | 27,2% | 77,9% |
| Perdas nas 4 primeiras semanas | 69% | 83% | 31% |
| Seats novos por mês (6 meses) | 21,5, estável | 9,2, caindo (4 em maio) | 33,2 (65 em maio) |
| MRR atual em logos em risco | R$ 35,1 mil (54%) | R$ 21,6 mil (71%) | zero |
| **Perda esperada por coorte de 90 dias, sem a aposta** | **39 seats (R$ 85 mil/ano)** | 20 seats (R$ 34 mil) | 22 seats (R$ 64 mil) |

*Perda esperada = usuários novos em 90 dias (64, 28 e 100) vezes a parcela que sai até a semana 8, ao preço de lista (R$ 180, 140 e 240 por usuário por mês).*

**O que favorece o SMB, e por que não basta.** O SMB tem a pior retenção: só 25 em cada 100 usuários ainda usam o produto, contra 38 em Mid-Market. Eles saem mais cedo (mediana de 1 semana ativa, contra 2), e a perda precoce chega a 63% sem gerente de sucesso (CSM), contra 48% com CSM. O SMB também responde por 17 dos 18 clientes que cancelaram. Mesmo assim, não é onde a aposta rende mais, por três razões. Primeira, entram poucos usuários novos e cada vez menos: 28 em 90 dias (4 em maio), contra 64 em Mid-Market. Em 2 a 3 semanas eu leria uns 5 usuários de SMB, contra uns 15 de Mid-Market, pouco para ver resultado. Segunda, a receita que ainda dá para proteger está em Mid-Market (R$ 65,0 mil por mês, contra R$ 30,2 mil em SMB). Terceira, os clientes novos de SMB caíram de 44 para 23 e depois para 5 por semestre, por uma causa que desconheço. Vou perguntar ao vivo se foi decisão comercial ou consequência da retenção. O mecanismo de saída é o mesmo nos dois segmentos (86 em cada 100 dos que saíram nunca passaram de seis ações por semana), então o que eu aprender em Mid-Market vale para o SMB.

**Por que não Enterprise.** Enterprise é o segmento com mais receita (52% do total), mas hoje a retenção não é o problema dele: 73 em cada 100 usuários ficam, nenhuma conta está em risco, 64 em cada 100 contas têm CSM e 86 em cada 100 usuários têm patrocinador executivo (sponsor). Só 8 em cada 100 usuários saem em 4 semanas. Com a mesma aposta, o ganho em usuários seria parecido (2,0 a cada 90 dias, contra 2,3 em Mid-Market), mas a ligação entre ritmo e retenção é mais fraca: os usuários sem ritmo ainda ficam 58 em cada 100 (18 em Mid-Market), então outros fatores os seguram. A pergunta de Enterprise é como crescer a receita (expansão), não como reter. Vou acompanhar os usuários que entraram no primeiro trimestre de 2026, mais fracos nas semanas 8 e 12 (63 e 61 em cada 100, contra cerca de 85 e 82). As amostras são pequenas.

**Onde o impacto cai.** Sem a aposta, Mid-Market deve perder cerca de 39 dos 64 usuários que entram a cada 90 dias, o maior volume futuro de perda entre os segmentos. Dá para identificar quem está em risco: 97 usuários tiveram um bom primeiro resultado sem criar ritmo, e 85 em cada 100 desses saem.

**A aposta.** *Uma primeira rotina que nasce na primeira sessão, volta com o consentimento do usuário e se espalha pela conta.* Para usuários novos de Mid-Market, a aposta transforma o uso pontual em uma rotina semanal (mais de 10 ações por semana até o fim da semana 3). Ela tem três módulos e uma regra: o Copilot só age quando o usuário diz sim. (1) **Primeira rotina.** O Copilot vai propor uma tarefa que se repete por natureza (resumo semanal, preparação de reunião), feita sobre o material do próprio usuário e sem tarefas de alto risco no começo. O resultado vai dizer em que se baseou, e o usuário poderá conferir a fonte ou marcar "isso está errado" com um clique. No fim, o Copilot vai sugerir um dia e um horário para repetir a tarefa, e só agenda se o usuário aceitar. (2) **Retorno com consentimento.** Nos dias 2 a 10, o Copilot vai enviar convites com uma ação concreta ("Quer que eu prepare seu resumo?") e só executa depois de um toque. (3) **Recap e time.** O recap semanal vai ser o resultado da rotina agendada, e a rotina de um usuário poderá virar ponto de partida de um clique para colegas. As telas estão no protótipo.

**O que vai primeiro.** Três itens são inegociáveis. (1) A rotina da primeira sessão: sem uma tarefa recorrente agendada, o Copilot não tem como trazer o usuário de volta (203 dos 216 usuários perdidos nunca chegaram ao ritmo). (2) Os convites de retorno por tempo, com consentimento: a janela é de dias, e 55 em cada 100 usuários com bom primeiro resultado e sem ritmo que saem já saíram em 2 semanas. (3) O recap como resultado da rotina: é a recompensa visível que dá motivo para manter a rotina, e custa pouco. Vou adiar os convites por evento, porque os convites por tempo cobrem a mesma janela sem integração de calendário ou e-mail. Vou adiar a biblioteca do time, porque a rotina entrega valor a um usuário sozinho e o efeito de equipe só aparece como associação. Ficam fora também a memória (sem evidência independente), as integrações com Slack e a extensão (pesadas), e qualquer ação do agente sem comando do usuário, inclusive envio automático a terceiros: a rotina prepara e o usuário envia. Em Mid-Market a qualidade pesa, e o consentimento mantém o controle com o usuário.

**A conta de impacto.** Meço o resultado pela *retenção na semana 8 dos usuários novos de Mid-Market*: a parcela dos que entraram e ainda usam o produto 56 dias depois (com uso nos últimos 21 dias). Hoje são 38,4 em cada 100 (310 usuários com 8 semanas ou mais; outra tabela dos dados dá 37,6).
- Mid-Market recebe 64 usuários novos a cada 90 dias (média de seis meses). Hoje 28 em cada 100 chegam ao ritmo até a semana 3, e o caso base eleva isso em 10 pontos.
- Na semana 8, ficam 91 em cada 100 usuários com ritmo e 18 em cada 100 sem ritmo. Cada ponto a mais de ritmo soma então 0,73 ponto de retenção. Assumo que só 50% desse efeito é causado pela aposta (premissa editável).
- Caso base: 10 × 0,73 × 50% = 3,6 pontos a mais de retenção (de 38,4% para 42,0%), ou 2,3 usuários a mais a cada 90 dias. Na empresa toda entram cerca de 192 usuários a cada 90 dias, e a retenção combinada sobe 1,2 ponto (de 57,3%).
- Receita: cada usuário paga R$ 180 por mês, ou R$ 2.160 por ano. Como parte deixa de pagar entre as semanas 8 e 24, multiplico por 0,84 (premissa), e cada usuário salvo vale cerca de R$ 1,8 mil por ano.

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

**SMB como segmento principal.** O SMB tem a pior retenção, e escolher Mid-Market foi a decisão mais difícil (as evidências estão na seção 2). Deixo o SMB de lado por três razões. Primeira, a entrada de usuários colapsou: eram 35 por mês em março de 2025 e foram 4 em maio de 2026. Segunda, com tão poucos usuários novos, um sinal de 2 a 3 semanas seria ilegível. Terceira, não sei a causa da queda. Se a rotina funcionar em Mid-Market, vou testá-la no SMB. Volto ao assunto quando a sessão ao vivo esclarecer se o SMB está sendo despriorizado de propósito.

**Qualidade das respostas e citações de fonte.** É o concorrente mais forte da aposta. Entre os usuários de Mid-Market com 8 semanas ou mais, ficam 21 em cada 100 dos que reportaram uma resposta errada, contra 47 em cada 100 dos que não reportaram. Além disso, 11 contas pedem citações de fonte. A qualidade tem impacto, mas fica em segundo lugar por duas razões. Primeira, o ganho é menor que o da rotina: reduzir em 10 pontos a parcela que reclama soma cerca de 1,3 ponto de retenção (com 50% de causalidade), contra 3,6 do ritmo no caso base. Segunda, corrigir a qualidade de verdade (recuperação e calibração das respostas) é grande demais para a primeira versão. Dentro da aposta, reduzo o risco com medidas baratas: a primeira tarefa usa material do próprio usuário, o resultado diz em que se baseou, o usuário confere a fonte ou marca "isso está errado" com um clique, e nada é enviado a terceiros sem o usuário. Não prometo citações por trecho, porque exigiriam uma capacidade nova. A qualidade entra como métrica de contrapeso, e ultrapassar o limite reabre a discussão.

**Cobertura humana: mais gerentes de sucesso (CSMs) ou um programa de patrocinador executivo (sponsor).** Usuários com sponsor ficam 56 em cada 100, contra 36 sem, e começam melhor (61 em cada 100 tiveram um bom primeiro resultado, contra 49). Mas só 41 usuários têm um, e eles vêm de 4 contas, então não dá para separar o efeito do sponsor do efeito de contas que já eram engajadas. Usuários com CSM não ficam mais (37 em cada 100, contra 39). Contratar não escala em Mid-Market, onde o custo de aquisição já é de R$ 6 mil por cliente. A aposta transforma em produto o que um sponsor faz: um ritual recorrente com um dono visível.
