# Shift — Identidade Visual

Proposta de identidade para o **Shift**, produto de IA enterprise da Enter. Deriva do sistema visual da marca-mãe (minimal, corporativo, confiável) mas carrega personalidade de produto: movimento, precisão e uma sensação de "copiloto que puxa você para frente".

Referência da marca-mãe: https://www.getenter.ai/ — navy profundo, acento vibrante, sans-serif técnica, bastante whitespace, flat.

---

## 1. Conceito

**"Shift" = deslocamento.** A marca comunica *mudança de marcha*: trabalho que estava manual agora anda sozinho, decisões que estavam travadas agora destravam. A identidade materializa isso com:

- **Geometria com um corte diagonal** (o "shift" visual — uma barra que atravessa, um deslocamento de eixo).
- **Paleta sóbria com um disparo de cor viva** para marcar o momento em que algo se move.
- **Tipografia técnica**, mas com um itálico expressivo reservado para verbos de ação.

Tom: confiável como infraestrutura, afiado como ferramenta. Nada de "mágico" ou "fofinho" — Shift é para times de operação séria.

---

## 2. Logotipo

### Wordmark
`shift` em minúsculas, sans-serif geométrica, tracking apertado (-2%), com o **"i" substituído por uma barra diagonal** (`/`) que inclina 15° para a direita. A barra é o símbolo isolável.

```
sh / ft
```

- O slash é sempre no acento (ver §3). Branco sobre fundo escuro, acento sobre fundo claro.
- Versão compacta (favicon, app icon): só a barra `/` dentro de um quadrado de cantos arredondados (4px em 32px).

### Assinatura institucional
`shift / by enter` — a barra do wordmark vira separador entre produto e empresa. Usa o mesmo slash, mesma inclinação.

### Proteção e tamanho mínimo
- Área de respiro = altura do "h" em todos os lados.
- Mínimo digital: 64px de largura. Abaixo disso, usar só a barra.

---

## 3. Paleta

| Papel | Nome | Hex | Uso |
|---|---|---|---|
| Base escura | **Ink** | `#0B1220` | Fundos principais, texto sobre claro |
| Base clara | **Paper** | `#F5F6F8` | Fundos de apoio, superfícies |
| Branco puro | **White** | `#FFFFFF` | Texto sobre escuro, cards |
| Acento primário | **Signal** | `#2EE6A6` | CTAs, estados ativos, a barra `/` |
| Acento secundário | **Spark** | `#5B8CFF` | Links, dados em gráficos, hover |
| Alerta | **Flare** | `#FF6B4A` | Churn, risco, variação negativa |
| Neutros | Slate 100–900 | `#EEF0F3` → `#1A2233` | UI, bordas, texto secundário |

**Regras de uso**
- Signal nunca ocupa mais de ~8% da área de uma tela. É pontuação, não tapete.
- Ink é a cor dominante em materiais de produto; Paper domina em decks e documentos.
- Flare só aparece onde há risco real — não é decoração.
- Gradiente permitido, discreto: `Ink → #122038` em 180°. Nada de gradiente arco-íris.

---

## 4. Tipografia

- **Display & UI:** *Inter* (ou *Söhne* se houver verba) — pesos 400, 500, 700. Tracking -1% nos títulos.
- **Mono (dados, código, métricas):** *JetBrains Mono* — pesos 400, 600. Usada em dashboards, números-chave e qualquer coisa que peça precisão.
- **Itálico de ação:** *Inter Italic 500* reservado para verbos ("retain", "shift", "move") em headlines. Nunca em parágrafo.

Escala (web / deck):

| Papel | Tamanho | Peso |
|---|---|---|
| H1 | 56 / 44 | 700 |
| H2 | 36 / 28 | 600 |
| H3 | 24 / 20 | 600 |
| Body | 16 / 15 | 400 |
| Caption | 13 | 500 |
| Metric | 48 mono | 600 |

---

## 5. Sistema gráfico

- **The Slash (`/`):** elemento-mãe. Inclinação fixa de 15°. Serve como separador, bullet, marcador de progresso, borda de card em destaque.
- **Grid diagonal:** backgrounds de hero usam uma malha de barras `/` em Slate 900 sobre Ink (opacidade 6%). Sutil, só percebido no zoom.
- **Cards:** cantos 12px, borda 1px Slate 800 no dark, sombra única `0 1px 2px rgba(0,0,0,.06)` no light. Sem skeuomorfismo.
- **Gráficos:** linhas 2px, Signal para série principal, Spark para comparação, Flare para variação negativa. Fundos de gráfico nunca têm gradiente.
- **Ícones:** stroke 1.5px, cantos arredondados 2px, estilo Lucide. Nunca preenchidos exceto quando ativos.

---

## 6. Fotografia e ilustração

- **Fotografia:** evitar stock corporativo genérico. Quando usar pessoas, preferir retratos reais de clientes, 3/4, iluminação natural, com uma *overlay Ink 20%* para unificar. Nunca pessoas sorrindo para a câmera segurando notebooks.
- **Ilustração:** proibida ilustração "SaaS roxinho". Quando precisar visualizar conceito, usar **diagramas isométricos monocromáticos** em Slate + Signal como único acento. Linhas finas, nada de gradiente.
- **Produto:** screenshots de produto sempre em dark mode nos materiais de marca.

---

## 7. Movimento

- **Timing:** 180ms para microinterações, 320ms para transições de página. Easing `cubic-bezier(0.2, 0.8, 0.2, 1)`.
- **Assinatura:** o slash `/` pode "varrer" da esquerda para a direita como transição de seção em vídeos e decks. É *o* movimento da marca — usar com economia.
- Nada de parallax, nada de confete, nada de "AI shimmer" genérico.

---

## 8. Tom de voz (rápido)

- Frases curtas. Verbo primeiro quando possível.
- Números concretos > adjetivos. "Reduz 32% do churn" > "Reduz drasticamente o churn".
- Nunca "revolucionário", "mágico", "powered by AI". A IA é meio, não mensagem.
- Inglês nos materiais do case (requisito Enter). Português interno pode ser mais solto.

---

## 9. Aplicações mínimas para o case

Para a working session com fundadores + Head of Product, aplicar a identidade em:

1. **Capa do documento de diagnóstico** (Ink + wordmark + headline com itálico de ação).
2. **Design doc de 1 página** (grid de dois, Signal apenas no nome da aposta).
3. **Protótipo da aposta** — dark mode, Signal nos CTAs, mono nas métricas.
4. **Planilha de impacto 90 dias** — mesma paleta aplicada a células-chave (não é obrigatório, mas diferencia).

---

## 10. O que esta identidade *não* é

- Não é a identidade da Enter copiada. Compartilha DNA (minimal, enterprise, sans técnica), mas Shift tem o slash, tem o Signal, tem o itálico de verbo. Enter é instituição; Shift é ferramenta.
- Não é "friendly AI brand". Não tem mascote, não tem emoji na UI, não tem copy exclamativa.
- Não é definitiva. É um ponto de partida coerente para o case — decisões finais ficam com você (regra de ouro do repo).

---

**Status:** proposta inicial 🔶 — aguarda decisão do owner antes de virar referência fixa.
