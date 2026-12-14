# Decisão: princípios de qualidade da primeira tarefa (ideia 1)

Data: 2026-12-14 · Decidido pelo usuário.

## O que foi decidido
Entram como princípio de design da primeira tarefa (ideia 1) seis medidas:
1. Primeira tarefa ancorada em material do próprio usuário (documentos, e-mails), não pergunta aberta.
2. Evitar tarefas de alto risco no começo (números, cláusulas, texto voltado a cliente).
3. Escopo declarado no resultado ("Baseado em: seus 3 últimos documentos").
7. "Conferir fonte" em um clique.
8. "Isso está errado" em um clique, com correção visível.
11. Nunca enviar automaticamente a terceiros: a rotina prepara, o usuário envia.

## Por quê
Custo baixo e atuam exatamente no primeiro resultado. Protegem o que a aposta cria: uma rotina agendada roda toda semana, e cada rodada é uma chance de quebrar a confiança (Cluster B). Seats MM com reclamação de qualidade retêm 21% na semana 8 contra 47% sem (associação, não causalidade).

## Fora (por ora)
- 9 (confiança calibrada / "não tenho certeza"): grande, exige calibração; motivo de qualidade seguir em NOT to pursue.
- 4 (chips de fonte), 10 (disjuntor), 12 (medição por resultado): ainda em aberto.

## Decidido depois
- **Sem chips de fonte (4):** o protótipo usa só o escopo declarado (3); sem dependência de capacidade nova.
- **Contrapeso de qualidade (recomendação da IA, a confirmar pelo usuário):** manter "% de seats MM que reportaram resposta errada", hoje 40%, retirada em 45%, como contrapeso oficial. A taxa por resultado marcado como errado (gerada pelo botão 8) entra como instrumentação, sem valor de hoje, e vira gatilho mais sensível após 2 semanas de dados.

## Pendente
- Confirmar o contrapeso acima.
- Pergunta para o live: o Copilot já mostra fontes?
