# A solução priorizada: "rotina que nasce no primeiro uso, volta com consentimento e se espalha pela conta"

Aposta única, 3 módulos, 7 ideias. Hipótese: H-B (ritmo de uso nas semanas 2–3 → retenção de MM na semana 8). Princípio: o produto só age quando o usuário aceita.

## Módulos
- **M1 Primeira rotina:** 1 (primeira tarefa guiada por função) + 3 (que se repete por natureza) + 7 (rotina com um clique).
- **M2 Retorno com consentimento:** 6 (convites nos dias 2–10) + 8 (convites por evento).
- **M3 Recap e time:** 5 (recap semanal, saída da rotina agendada) + 19 (biblioteca de rotinas do time).

## Cada ideia
1. **Primeira tarefa guiada por função.** O seat escolhe sua função e recebe uma primeira tarefa pronta, em vez da tela em branco. Dados: 121 dos 216 seats MM perdidos nunca tiveram FV nem ritmo (47% saem com ≤1 semana); starter prompts pedidos por 8 contas (Cluster A); persona varia pouco (ritmo de 17% a 36%), então função basta. Mede: FV@D7 (50% hoje). Risco: prompt genérico dá FV sem ritmo.
2. **3. Tarefa que se repete por natureza.** Entre as tarefas possíveis por função, a primeira é uma que o trabalho refaz (resumo semanal, preparação de reunião). Dados: 97 seats MM tiveram FV e não repetiram; 85% saem; com ritmo, 86–92% ficam. Mede: % de primeiros resultados que são tarefas recorrentes. Risco: lista de tarefas recorrentes ainda não validada em entrevistas.
3. **7. Rotina com um clique.** Ao final do primeiro resultado: "repetir toda segunda, 9h?". O aceite é o consentimento para execuções futuras. Mede: % de seats com rotina agendada. Risco: sem dado direto de aceite (premissa editável).
4. **6. Convites de retorno com consentimento (dias 2–10).** Mensagens em cadência, propondo uma ação concreta; o produto executa só após o aceite de 1 toque. Dados: entre perdidos com FV e sem ritmo, 39% saem em ≤1 semana, 55% em ≤2, 63% em ≤3. Mede: taxa de aceite e % de seats com ritmo até a semana 3. Risco: spam (limitar frequência, parar após recusa).
5. **8. Convites por evento.** Mesmo princípio de 6, disparado por contexto (reunião próxima, e-mail relevante): "Você tem uma reunião em breve. Quer que eu prepare um resumo?". Mais preciso que 6 (chega quando há necessidade). Sem dado direto; exige integração de calendário/e-mail (no protótipo, simulada; no documento, declarar dependência). 6 serve de alternativa sem integração.
6. **5. Recap semanal.** É a saída da rotina agendada em 7 (o consentimento já foi dado ao agendar). Dados: weekly digest pedido por 6 contas (espelho do que o CSM faz manual); INT-02 (Enterprise). Chega depois da semana 1: cerca de 114 dos 203 seats MM perdidos sem ritmo passam da semana 1 (estimativa a partir de 82 × 61% + 121 × 53%). Risco: chega tarde sozinho; depende de 1, 3 e 6 para sustentar a semana 1.
7. **19. Biblioteca de rotinas do time.** A rotina de um seat pode ser compartilhada e adotada por colegas com um clique, alimentando o 1 e o 3 dos próximos seats da conta. Dados (associação, não causa): com FV próprio, ficam 40% se poucos colegas tiveram FV e ~50% se muitos; contas maiores têm menos ritmo (37% → 22%); conta MM tem 11,7 seats em média. Risco: evidência mais fraca; é a candidata natural a adiar.

## Como se relacionam
Entrada: 1 → 3 → 7 (escolher a tarefa, garantir que se repete, agendar). Gatilho antes da primeira execução: 6 (por tempo) e 8 (por evento), ambos por convite. Saída: 5 (o recap entregue pela rotina agendada). Expansão: 19 (a rotina vira modelo de entrada para colegas, voltando a 1 e 3). 7 e 5 são o mesmo mecanismo (agendar e entregar); 6 e 8 são o mesmo mecanismo com fontes de disparo diferentes.

## Parâmetros editáveis do modelo
(a) % de seats que concluem a primeira rotina (FV@D7); (b) % que agendam; (c) taxa de aceite dos convites; (d) % de seats com FV que chegam ao ritmo até a semana 3 (p(active|FV)); (e) efeito de equipe (19).

## O que fica de fora e por quê
16/18 (substituídas por 19), 20/21 (pesadas), 23–25 (sem evidência independente), 12/13/22 (integrações), 14 (age sem comando), 15 (Goodhart), 26–28 (qualidade vira guardrail), 29 (CSM sem efeito), 30 (preço); 2, 4, 9, 10, 11, 17 subsumidas ou passivas.
