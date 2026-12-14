# Brainstorm de soluções para a H-B em Mid-Market (passo 5, divergente; nada priorizado)

Hipótese (escolhida pelo usuário): levar o seat MM (e o time) a repetir um uso valioso nas semanas 2–3 → ritmo recorrente até o fim da semana 3 → retenção de MM na semana 8 sobe. O primeiro resultado útil é a etapa inicial da solução.

Fatos de MM que condicionam as ideias (fonte: `03-dados/analises/`, `03-dados/eda-inicial.md`):
- Perdidos com FV: 38% saem com ≤1 semana ativa, 54% ≤2, 61% ≤3 (mediana 2). O gatilho precisa agir nos primeiros dias.
- Seats ativos MM usam pelo menos semanalmente (95% usaram nos últimos 7 dias). Ritmo candidato: >10 ações/semana.
- Conta MM mediana: 11,5 seats; a survival varia entre contas mais que o esperado por acaso.
- CSM em 36% dos seats, sem efeito (37% com vs 39% sem). Sponsor em 12% (56% vs 36% ficam; n=41).
- Qualidade: 40% dos seats reportaram problema; 43% dos perdidos. Cluster B (citações de fonte, 11 contas, MM+Enterprise).
- Pedidos (Cluster A): starter prompts por função (8 contas), weekly digest (6 contas, espelho do que o CSM faz manual). INT-02 (Enterprise): o recap de segunda do CSM traz o time de volta.

## A. Começar bem (etapa inicial; o primeiro resultado já deve ser repetível)
1. Primeira tarefa guiada por função/persona (starter prompts por papel).
2. Primeiro resultado com os dados do próprio usuário (conectar uma fonte) e com fonte citada.
3. Escolher como primeira tarefa algo que se repete por natureza (resumo semanal, preparação de reunião).
4. Biblioteca de modelos "o que times como o seu fazem".

## B. Trazer de volta e criar ritmo (núcleo da H-B)
5. Recap semanal automático feito pelo produto (digest de valor).
6. **(revisada em 2026-12-14, decisão do usuário)** Convites de retorno com consentimento nos dias 2–10: mensagens em cadência definida, cada uma propondo uma ação concreta no contexto do usuário (ex.: "Você tem uma reunião em breve. Quer que eu prepare um resumo?"). O produto só executa depois que o usuário aceita (1 toque), mostra o que vai preparar e as fontes, e permite adiar ou silenciar. Princípio: o produto não opera sem comando do usuário. Parâmetro novo do modelo: taxa de aceite do convite (premissa editável, sem dado hoje). Exemplo de reunião exige integração de calendário; versão sem integração: convite ligado à rotina agendada pelo próprio usuário.
7. Rotina com um clique ("toda segunda, 9h").
8. Gatilho por evento (calendário/e-mail → preparação ou rascunho pronto).
9. Retomar o trabalho parado ("você deixou isso pela metade").
10. Segunda tarefa imediata depois do primeiro resultado.
11. Agendar a volta no onboarding ("quando quer seu recap?").
12. Mensagem onde a pessoa já está (Slack, Teams, e-mail).
13. Extensão/atalho dentro do fluxo de trabalho.
14. "O que o Copilot fez enquanto você estava fora" (reativação com contexto). ⚠ conflita com o princípio acima (o produto agiria sem comando); pendente de decisão do usuário.
15. Meta semanal pessoal visível (risco de Goodhart).

## C. Equipe e conta (específico de MM)
16. Compartilhar um resultado com um colega (o colega entra com contexto).
17. Recap semanal do time.
18. Convite a colegas inativos ("a Ana usou X, quer ver?").
19. Biblioteca/rotinas compartilhadas do time.
20. Painel de adoção da conta para o dono/admin com o próximo passo sugerido ("sponsor-lite").
21. Kickoff guiado de conta com 3 casos de uso para o time.
22. Copilot em canal compartilhado (Slack): o uso fica visível ao time.

## D. Investimento (custo de sair)
23. Memória por seat (aprende estilo, fontes e contexto).
24. Biblioteca pessoal de rotinas.
25. Conexão progressiva de fontes, uma por semana, cada uma com um benefício.

## E. Confiança (MM é mais sensível a qualidade)
26. Citações de fonte e sinal de confiança em cada resposta.
27. "Verificar em 1 clique" e correção de resposta errada que mostra a correção.
28. Começar por tarefas em que o produto é mais confiável.

## F. Fora do produto puro
29. Playbook automático para o CSM quando o ritmo de um seat cai (onde há CSM).
30. Crédito/desconto por uso (alavanca de preço).
