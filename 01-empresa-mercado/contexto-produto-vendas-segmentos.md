# Contexto: produto, vendas, CSM e segmentos

> Origem: brainstorm da sessão de planejamento. **Fatos** = do briefing. **Inferência/hipótese** = leitura nossa, a validar nos dados.

## Produto (Shift Copilot)
- **Fato:** agente de IA embutido no fluxo do cliente enterprise; responde e produz rascunhos fundamentados nos documentos/dados do cliente, às vezes com referências às fontes.
- **Inferência:** quase certamente RAG (busca nos documentos do cliente + geração). As referências existem para o usuário verificar a resposta.
- Dois tipos de entrega: **resposta** (risco: errada/incompleta) e **rascunho** (risco: usuário reescreve tudo).
- Por que importa para retenção (hipóteses): valor depende da qualidade a cada uso; depende dos dados indexados do cliente; não é hábito natural (usuário não *precisa* abrir); o primeiro valor (dia 7) pode decidir o resto.
- **Três famílias de causa de abandono a testar:** qualidade (resposta decepcionou), ativação (nunca chegou ao primeiro valor), hábito (gostou mas esqueceu de voltar). Cada uma pede intervenção diferente.
- **Lacunas do briefing:** qual é o "momento de valor"? casos de uso reais por persona? existe loop de feedback? o que é a "Feature X"? o que traz o usuário de volta após o onboarding?

## Vendas
- **Fato:** venda por seat, contrato anual; conta (logo) compra um bloco de seats. Logos grandes: CSM dedicado + sponsor executivo; menores: self-serve.
- Seat vendido ≠ seat usado: estados contracted → onboarded → active (`accounts`).
- Duas camadas de retenção que não andam juntas: **seat** (uso) e **conta/receita** (renovação). Conta pode renovar com seats parados ou encolher o bloco (contraction).
- Contrato anual esconde o churn: a receita só cai na renovação; o sinal real está no uso, antes da `renewal date`.
- Retenção de seat só vira receita ao atravessar a renovação; um seat retido numa conta que já ia renovar não gera receita incremental → relevante para o modelo e para a janela de 90 dias.
- Se a aposta depende de CSM, só alcança logos grandes; se vive no produto, alcança todos.

## CSM (Customer Success Manager)
Pessoa da Shift que, após a venda, garante que o cliente use o produto e tenha resultado, para que renove. Acompanha onboarding, faz reuniões, resolve problemas, avisa quando o uso cai. Medido em retenção/receita da conta. Na Shift, só logos grandes têm CSM dedicado. É variável nos dados (flags) e pode ser o "usuário interno" do protótipo.

## Segmentos (Enterprise, Mid-Market, SMB)
Faixas de tamanho do **cliente** (empresa), não do usuário. Definição exata da Shift: ver `accounts.segment`; se inconsistente, registrar como premissa.
- Quem decide × quem usa: SMB ≈ mesma pessoa; Enterprise = comprador diferente do usuário.
- Atrito até o primeiro valor: Enterprise tem integração/segurança/permissões; SMB é rápido mas sem ajuda se travar.
- O que mantém o uso: Enterprise tem apoio humano (CSM, sponsor); SMB depende só do produto.
- Churn: Enterprise lento, raro e grande (contração antes do cancelamento); SMB frequente e rápido, valor pequeno por conta.
- Economia: ARPU/CAC altos justificam intervenção cara no Enterprise; no SMB tem que ser produto/automação (`unit_economics`).
- **Cuidados:** retenção "blended" esconde misturas; pools diferem em seats × receita; segmento é **confundidor** (CSM, tamanho, maturidade) → comparar dentro do segmento.

## Hipóteses a testar quando houver dados (não são conclusões)
- Curvas de `cohort_retention` caem em momentos diferentes por segmento.
- A causa dominante varia por segmento (ativação × qualidade × hábito).
- Valor em receita concentrado em poucos logos Enterprise; volume de seats perdidos concentrado em SMB.
- Gap contracted → onboarded → active relevante (problema de ativação, não de retenção).
- Efeito CSM/sponsor é real ou só viés de seleção?

## Perguntas abertas (decisões do usuário)
1. Problema de retenção é mais de **seat** ou de **conta**?
2. Foco em logos grandes, cauda self-serve ou ambos?
3. Proteger receita de curto prazo ou construir hábito cedo?
4. Quem é o "usuário" da aposta: seat, CSM ou sponsor?
