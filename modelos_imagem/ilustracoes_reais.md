# Ilustrações Concretas em SVG (Coisas Reais, Sem Parágrafos)

Quando o espectador precisa **ler frases na tela** enquanto **ouve outra frase no áudio**, os dois canais competem e a atenção quebra. A solução é substituir blocos de texto por **desenhos SVG de coisas reais** (objetos, cenários em corte, metáforas físicas) com **apenas rótulos de 1 a 3 palavras idênticas às faladas no áudio**.

---

## 1. Regra Visual-Primeiro

- **Desenhe o objeto ou a cena real** com formas geométricas simples (`<rect>`, `<circle>`, `<path>`, `<polygon>`, `<ellipse>`, `<line>`).
- **Zero frases explicativas no slide:** quem explica é a voz. A imagem mostra o *quê* e o *como* visualmente.
- **Mesmos termos do áudio:** se a narração diz *"água congelada"*, escreva `Água congelada` (não troque por outro sinônimo na tela).

---

## 2. Catálogo de Ilustrações Reais Reutilizáveis

### A. Recipiente / Experimento Físico (ex.: copo, tanque, béquer)
Ideal para mostrar flutuação, mistura, nível, pressão ou volume.

```xml
<!-- Copo transparente com líquido e objeto flutuando -->
<path d="M 480 200 L 520 540 L 760 540 L 800 200" fill="none" stroke="#475569" stroke-width="5"/>
<polygon points="502,300 778,300 760,536 520,536" fill="#dbeafe"/>
<!-- Objeto flutuando (92% submerso) -->
<rect x="580" y="286" width="120" height="90" rx="10" fill="#ffffff" stroke="#0284c7" stroke-width="3"/>
<text x="640" y="338" text-anchor="middle" font-family="sans-serif" font-size="20" font-weight="bold" fill="#0369a1">Gelo</text>
<text x="640" y="470" text-anchor="middle" font-family="sans-serif" font-size="22" font-weight="bold" fill="#1e40af">Água</text>
```

### B. Cenário em Corte Transversal (ex.: lago, solo, prédio, rede)
Ideal para explicar camadas, temperatura, sinal ou fluxo oculto.

- Desenhe faixas horizontais orgânicas ou retas representando céu/ar, superfície (ex.: placa de gelo, solo, telhado), meio e fundo — e coloque **elementos reais simples** (ondas, peixes como `<ellipse>` + `<polygon>`, setas de calor/vento, prédios como retângulos com janelas).

### C. Objeto do Cotidiano com Ação (ex.: garrafa estourando, xícara, satélite, celular)
Ideal para ancorar o conceito no concreto antes de abstrair:

- **Garrafa / Container:** `<rect>` do corpo + `<rect>` fino do gargalo + linhas radiais (`<line>`) indicando pressão/expansão `+9%`.
- **Satélite:** quadrado central (`<rect>`) + dois painéis solares azuis nas laterais + arcos (`<path>`) emitindo sinal.
- **Celular / Tela:** `<rect rx="18">` escuro com tela clara interna e ícone de antena/ponto no mapa.
- **Iglu / Abrigo:** semicírculo (`<path d="M 440 480 A 180 180 0 0 1 800 480 Z">`) com linhas de vento congelante desviando por fora.

### D. Pessoas / Grupo como Metáfora (ex.: metrô lotado vs. roda de mãos dadas)
Ideal para analogias físicas sem precisar de texto:

- **Pessoa mínima (ícone limpo):** `<circle r="16">` para a cabeça + `<path>` ou `<rect rx="10">` para o tronco.
- Agrupe os ícones apertados à esquerda (`Compacto`) e em círculo ligados por linhas à direita (`Espaço vazio`).

---

## 3. Checklist Rápido de Imagem Sem Competição

1. Consigo entender a cena em **1 segundo sem ler nenhuma frase**?
2. Cada texto na tela tem no máximo **1 a 4 palavras** (ou é um número)?
3. As palavras escritas são **exatamente as mesmas** que o narrador fala naquela cena?
