# Protótipo (3 telas) e design doc de 1 página: rascunho de estrutura

Regra do projeto: as decisões de design são do usuário. Abaixo estão o que saiu do documento (detalhe da aposta), as premissas derivadas dos dados e **candidatas** a decisão, com a alternativa rejeitada de cada uma. O usuário escolhe de 2 a 3.

## O fluxo (um só, 3 telas; uma tela por item inegociável do documento)
1. **Primeiro resultado e rotina.** O seat escolhe sua função, o Copilot faz a primeira tarefa (recorrente por natureza: resumo semanal ou preparação de reunião) e a tela termina com "Repetir toda segunda, 9h?" [Agendar]. Estados críticos: resultado com fontes; resultado vazio ou erro; agendar / não agora.
2. **Convite de retorno (dia 3 a 4).** Mensagem que propõe uma ação concreta ("Quer que eu prepare o resumo da sua semana?") com prévia do que será preparado e as fontes; botões [Preparar] [Depois] [Silenciar]. O produto só executa após o toque. Estados: aceito, adiado, silenciado, sem contexto.
3. **Recap na data agendada.** A saída da rotina agendada na tela 1, com o resultado pronto e um passo seguinte de um clique. A biblioteca do time fica adiada e aparece no máximo como indicação "em breve".

## Onde o número aparece na tela (o que o modelo pede para apontar)
- "Agendar" (tela 1) produz o parâmetro **% de seats com rotina agendada**.
- "Preparar" (tela 2) produz a **taxa de aceite dos convites**.
- O recap entregue (tela 3) é o que sustenta o **ritmo até a semana 3** (indicador antecedente) e, daí, a retenção na semana 8.
- Contrapesos visíveis: FV@D7 na tela 1; reclamações de qualidade em cada resultado; silenciar na tela 2.

## Premissas de design (derivadas dos dados; o usuário confirma)
- **Usuário:** seat de MM recém-onboarded (analistas, gerentes, diretores), sem CSM garantido (36% dos seats com CSM, sem efeito medido).
- **Momento:** primeira sessão e depois dos dias 3 a 4, quando 55% dos seats com FV e sem ritmo que saem já saíram em 2 semanas.
- **Estado de espírito:** ocupado, cético com respostas erradas (40% reportaram problema; Cluster B), sem tempo para configurar ("blank box", "no hand-holding", Cluster A) e querendo controle sobre o que o produto faz.

## Decisões candidatas (escolher 2 a 3; cada uma com a alternativa séria rejeitada)
- **D1. Convite com prévia e consentimento** × resultado já pronto ("o que o Copilot fez enquanto você estava fora"). Razão a favor: princípio do usuário (o produto só age com comando) e sensibilidade de MM à qualidade. Custo: depende do aceite.
- **D2. Uma primeira tarefa sugerida, com "trocar"** × menu de tarefas para o usuário escolher. Razão a favor: o menu recria a tela em branco do Cluster A; custo: menos autonomia.
- **D3 (decidida pelo usuário, 2026-12-14). Agendar como passo opcional, mas sugerido, no fim do primeiro resultado** ("Quer que eu prepare isso toda segunda?", com sugestão de dia/horário e botão Agendar / Agora não) × agendamento ativado por padrão (rejeitado: o produto passaria a agir sem comando, contra o princípio de consentimento, e aumentaria o risco de silenciar tudo) × só um link discreto sem sugestão (rejeitado: depende de o usuário descobrir sozinho; a rotina é o que o modelo mede). Razão a favor: a sugestão no momento do primeiro valor sobe a taxa de rotinas criadas sem tirar o comando do usuário; custo: parte vai recusar, e a taxa de aceite é premissa editável do modelo (sem dado hoje).
- **D4. Não mostrar contador de uso ao usuário** × mostrar progresso semanal. Razão a favor: evita gamificação vazia (Goodhart); custo: perde um reforço visível.
- **D5. Convite ligado ao contexto** ("seu resumo de segunda") × lembrete genérico. Razão a favor: chega no momento em que há necessidade; custo: precisa de contexto confiável.

## Material do documento que passa para cá
As sete partes da aposta em detalhe (primeira tarefa por função, recorrente, agendar, convites por tempo, convites por evento, recap, biblioteca do time), com os dados de apoio: 121 perdidos sem FV nem ritmo (47% saem em 1 semana), 97 seats com FV e sem ritmo (85% saem), 8 contas pedem starter prompts, 6 contas pedem digest.

## Princípios de qualidade da primeira tarefa (decididos pelo usuário, 2026-12-14)
Opções 1, 2, 3, 7, 8 e 11: tarefa ancorada em material do usuário; sem tarefas de alto risco no início; escopo declarado; "conferir fonte"; "isso está errado"; nunca enviar a terceiros automaticamente. Ver `04-decisoes/2026-12-14-principios-qualidade-primeira-tarefa.md`. Em aberto: chips de fonte e contrapeso.
