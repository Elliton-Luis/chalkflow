# Guia Mestre de Design Visual Didático (`1280×720`)

Este diretório define o padrão de design das cenas em SVG do projeto. O objetivo não é enfeitar a tela nem repetir a narração, mas escolher **o formato visual mais simples e memorável para a ideia de cada cena**.

---

## 1. Processo obrigatório antes de desenhar qualquer cena

Antes de escrever o SVG de uma cena, a IA ou pessoa autora deve seguir 3 passos:

1. **Identificar a natureza da ideia:** É uma comparação? Um número surpreendente? Uma sequência? Um trade-off em duas dimensões? Uma causa e efeito?
2. **Consultar a Matriz de Decisão abaixo** e escolher o modelo que melhor representa essa estrutura de dados — **evitando repetir o mesmo modelo em cenas consecutivas** (regra anti-monotonia).
3. **Aplicar o Teste da Subtração e o Teste de Semicerrar os Olhos:**
   - *Subtração:* se uma caixa, borda, ícone ou palavra não ajuda a entender a ideia, remova. Menos caixas + mais espaço em branco = design mais bonito e legível.
   - *Semicerrar os olhos:* olhe para o quadro à distância; o **ponto focal único** deve saltar aos olhos em menos de 1 segundo.

---

## 2. Princípios de Design Didático (Mayer + Minimalismo)

Baseado na Teoria Cognitiva da Aprendizagem Multimídia (Richard Mayer) e em design minimalista de informação:

- **1 Ideia por Cena:** se a cena tenta explicar dois conceitos desconexos, divida em duas cenas.
- **Zero Competição de Leitura (Visual-Primeiro):** nunca coloque frases longas ou parágrafos no slide enquanto o áudio fala outra coisa — o cérebro não consegue ler um texto e ouvir outro ao mesmo tempo. Use **rótulos de 1 a 4 palavras** e, **quando a cena tratar de algo físico e concreto em que visualizar importa**, use **desenhos SVG de coisas reais** ([ilustracoes_reais.md](ilustracoes_reais.md)).
- **Sincronia de Termos com o Áudio:** as poucas palavras escritas na tela devem ser **exatamente os mesmos termos** falados no áudio (se o áudio diz *"água congelada"*, não escreva *"gelo"* como termo diferente na tela).
- **Título como Insight Curto:** prefira títulos de poucas palavras alinhados ao que se vê (ex.: *"0,8% de fraude real"*).
- **Contiguidade Espacial:** coloque rótulos diretamente ao lado ou apontando para a parte do gráfico/diagrama que explicam. Nunca separe legenda e desenho em cantos opostos.
- **Não Redundância (Modalidade):** a narração explica os detalhes; a tela mostra a **estrutura visual**, palavras-âncora e números-chave.
- **Espaço Negativo Ativo:** mantenha margens mínimas de `64px` nas laterais (`x="64"` a `1216`) e `32px` a `40px` entre blocos. Não preencha vazios com enfeites.
- **Textura discreta:** use quando favorecer a atmosfera do tema, com pontos, papel, grade leve ou traços sutis em baixa opacidade. Mantenha contraste e legibilidade, evite texturas sob detalhes importantes e varie com moderação entre cenas; fundos lisos continuam adequados quando forem mais claros.
- **Fundos prontos:** `src/texturas.py` fornece `fundo_papel('folha')`, `fundo_papel('cartao')` e `fundo_papel('papel')`. Cada função retorna elementos SVG com fibras suaves, uma superfície clara para leitura e leve profundidade; insira-os no início do SVG e desenhe o conteúdo por cima. Não crie fundos concorrentes sobre esses elementos. O gerador básico usa esses três estilos alternadamente; cenas feitas sob medida podem adaptar a composição ou usar fundo liso.
- **Hierarquia Tipográfica Agressiva:**
  - Nível 1 (Título / Número Herói): `34px` a `96px`, negrito.
  - Nível 2 (Subtítulos / Rótulos de bloco): `21px` a `26px`, negrito.
  - Nível 3 (Apoio / Eixos / Notas): `16px` a `19px`, peso normal.
  - Máximo de 2 famílias no quadro: `sans-serif` (padrão) e `monospace` (apenas para números alinhados, métricas ou código).

---

## 3. Regra de Cores 60-30-10

Use cores com função semântica, nunca de forma aleatória:

- **60% Fundo:** `#f8fafc` (claro suave) ou `#ffffff` (cartões limpos). Em cenas de citação/impacto, pode inverter para `#0f172a` ou `#0f3d7a`.
- **30% Estrutura e Texto Neutro:** `#0f172a` / `#1e293b` para texto principal (evite preto puro `#000000`), `#475569` / `#64748b` para apoio, `#e2e8f0` / `#cbd5e1` para divisórias sutis.
- **10% Destaque Semântico (1 cor dominante por cena):**
  - Azul (`#2563eb` / `#0f3d7a`): conceito principal, estrutura, foco.
  - Verde (`#16a34a`): certo, benefício, ganho, meta atingida.
  - Vermelho (`#dc2626`): erro comum, o que não é, risco crítico, distorção.
  - Âmbar (`#d97706`): atenção, trade-off, operação contínua.
  - Roxo (`#7c3aed`) / Ciano (`#0284c7`): categorias secundárias, papéis, controle.

---

## 4. Matriz de Decisão: Qual modelo escolher?

| Natureza da informação na cena | Modelo mais memorável | Arquivo de referência |
| --- | --- | --- |
| **Algo físico/concreto onde visualizar importa** | Ilustração Concreta em SVG (só quando necessário) | [ilustracoes_reais.md](ilustracoes_reais.md) |
| **1 número ou taxa chocante** | Número Herói (*Big Stat*) | [graficos_diagramas.md](graficos_diagramas.md) |
| **Proporção / parte do todo** | Barra Proporcional | [graficos_diagramas.md](graficos_diagramas.md) |
| **Ranking ou comparação de valores** | Barras Horizontais Ordenadas | [graficos_diagramas.md](graficos_diagramas.md) |
| **Tendência, curva ou trade-off contínuo** | Gráfico de Curva (`<path>`) | [graficos_diagramas.md](graficos_diagramas.md) |
| **Classificação em 2 variáveis** | Plano Cartesiano / Matriz 2×2 | [graficos_diagramas.md](graficos_diagramas.md) |
| **O que é vs. O que não é / Antes vs. Depois** | Contraste Assimétrico em 2 Colunas | [blocos_ideias.md](blocos_ideias.md) |
| **1 conceito central e vários satélites** | Hub & Spoke (Núcleo + Raios) | [blocos_ideias.md](blocos_ideias.md) |
| **4 a 9 pilares ou áreas** | Grade Limpa (2×2 ou 3×3) | [blocos_ideias.md](blocos_ideias.md) |
| **Comparar vários itens por critérios** | Tabela Minimalista (sem grades pesadas) | [blocos_ideias.md](blocos_ideias.md) |
| **Etapas sequenciais (3 a 5 passos)** | Linha do Tempo Horizontal | [fluxos_hierarquias.md](fluxos_hierarquias.md) |
| **Processo com monitoramento contínuo** | Ciclo / Caixa Envolvente | [fluxos_hierarquias.md](fluxos_hierarquias.md) |
| **Decisões condicionais (Sim/Não)** | Árvore de Decisão / Fluxograma | [fluxos_hierarquias.md](fluxos_hierarquias.md) |
| **Níveis (Estratégia → Operação)** | Camadas Empilhadas / Pirâmide | [fluxos_hierarquias.md](fluxos_hierarquias.md) |
| **Mecanismo (Entrada → Processo → Valor)** | Ponte / Transformação | [fluxos_hierarquias.md](fluxos_hierarquias.md) |
| **Máxima, definição ou pergunta-guia** | Citação / Cartão Tipográfico | [falas_citacoes.md](falas_citacoes.md) |
| **Diálogo entre 2 vozes (Podcast)** | Contraponto em 2 Tons | [falas_citacoes.md](falas_citacoes.md) |

---

## 5. Especificações técnicas para `rsvg-convert`

- Canvas obrigatório: `width="1280" height="720" viewBox="0 0 1280 720"`.
- Sem quebra automática de linha: posicione cada `<text>` com `y` explícito.
- Escape caracteres XML: `&amp;`, `&lt;`, `&gt;`.
- Numeração discreta no rodapé: `x="1216" y="684" text-anchor="end" font-size="18" fill="#94a3b8"`.
- **Menos bordas, mais limpeza:** em vez de colocar `stroke` grosso em todo retângulo, use fundo `#ffffff` com borda sutil `#e2e8f0` (`stroke-width="1.5"`) ou apenas uma barra lateral/superior colorida de `4px` a `6px`.
