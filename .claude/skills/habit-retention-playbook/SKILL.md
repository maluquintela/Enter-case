---
name: habit-retention-playbook
description: Playbook de hábito e retenção de produto (Hooked, Fogg, Atomic Habits, Reforge, Hacking Growth, Product-Led Onboarding, Cold Start). Use ao gerar, criticar ou comparar soluções para fazer o usuário/seat repetir o uso, ao definir métrica de hábito ou ativação, ou ao escolher leading indicator e counter-metrics do case Shift.
---

# Playbook: transformar uso em hábito

**Regra do projeto (CLAUDE.md): o usuário decide.** Use este playbook para gerar opções, criticar e comparar. Nunca escolha a aposta, a priorização ou o MVP por ele. Todo número vem de `03-dados/` (recalculado), e correlação não é causa.

Base: resumo próprio de ideias de livros e autores de produto, a partir de fontes secundárias (ver `01-empresa-mercado/referencias-retencao-habito.md`). Não cite frases como se fossem dos livros sem conferir.

## Método (siga nesta ordem)

1. **Separe as etapas.** Setup → aha (primeiro valor) → hábito. Descubra em qual etapa está a perda (no case: 46% dos seats SMB perdidos já tinham FV, então a perda grande está depois do aha).
2. **Meça a frequência natural.** Antes de escolher um gatilho, calcule a cadência real de uso dos seats ativos (diária, semanal, esporádica). Não se cria gatilho que não existe naturalmente; forçar frequência maior que a real vira spam (Reforge).
3. **Defina a métrica de hábito** como ação orgânica × número de repetições × janela de tempo × quem. Exemplo candidato (a validar): ≥1 ação de valor em 2 semanas distintas nas semanas 1–3.
4. **Teste causalidade.** A métrica de ativação/hábito precisa ser causal. Cheque seleção (os seats já eram diferentes na semana 1?) e causalidade reversa. Trate simulações como tetos otimistas.
5. **Gere ideias por etapa do ciclo** e preencha todas as quatro:
   - Gatilho (externo → interno; chegar no momento em que a pessoa tem mais chance de agir)
   - Ação (a menor ação possível; ancorada numa rotina existente)
   - Recompensa (visível, imediata, com sensação de sucesso)
   - **Investimento** (memória, rotinas salvas, fontes conectadas; é o mais negligenciado)
6. **Passe cada ideia por dois filtros.**
   - Fogg: motivação, facilidade e gatilho coincidem no mesmo momento? Qual está faltando?
   - Clear: é óbvia, atraente, fácil, satisfatória? Onde está o atrito?
7. **B2B/SMB:** dê valor individual primeiro, depois equipe (Cold Start). Considere o papel de autoridade interna (sponsor), que um nudge de produto pode não replicar. Notificações têm limite de opt-out.
8. **Compare as soluções** com critérios explícitos: ataca a etapa de maior perda, sinal em 2–3 semanas, funciona sem CSM, cabe no protótipo, serve também a MM, qualidade da evidência. Os pesos são do usuário.

## Saída esperada
- Tabela de opções (etapa do ciclo, evidência, risco, esforço).
- Lista do que ainda não está medido e qual análise o mediria.
- Leading indicator candidato (semanas 2–3) e counter-metrics candidatas.
- Marque 🔶 em tudo que é decisão do usuário.

## Armadilhas
- Tratar FV como hábito (FV é aha; em SMB, FV=100% daria teto de survival de 32,2%).
- Confiar no sponsor artificial sem amostra (SMB com sponsor: 31 seats; IC do gap inclui zero).
- Aplicar simulação sobre o estoque de seats em vez do fluxo de 90 dias (SMB entra ~4–5 seats/mês).
- Ignorar que a literatura é majoritariamente de consumo.
