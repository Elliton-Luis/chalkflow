# Gráficos & Visualização de Dados

Modelos para transformar números, proporções, tendências e relações matemáticas em imagens que se explicam em segundos.

---

## 1. Número Herói (*Big Stat*)

**Quando usar:** quando **um único número** (ex.: `99,2%`, `0,8%`, `5×`, `20.000`) carrega o impacto da cena.
**Por que funciona:** isolar um número gigante no espaço negativo cria foco imediato e memorização forte.

```xml
<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720">
  <rect width="1280" height="720" fill="#f8fafc"/>
  <rect x="0" y="0" width="1280" height="96" fill="#0f3d7a"/>
  <text x="64" y="60" font-family="sans-serif" font-size="32" font-weight="bold" fill="#ffffff">A Ilusão da Acurácia Sem Contexto</text>

  <!-- Número gigante isolado à esquerda -->
  <text x="120" y="380" font-family="sans-serif" font-size="136" font-weight="bold" fill="#dc2626">0,8%</text>
  <text x="120" y="432" font-family="sans-serif" font-size="26" font-weight="bold" fill="#0f172a">das transações são fraude real</text>

  <!-- Contexto à direita (contraponto) -->
  <line x1="590" y1="200" x2="590" y2="520" stroke="#cbd5e1" stroke-width="2"/>
  <text x="640" y="290" font-family="sans-serif" font-size="28" font-weight="bold" fill="#1e3a8a">Um modelo que nunca alerta nada:</text>
  <text x="640" y="346" font-family="sans-serif" font-size="24" fill="#334155">• Acurácia aparente: 99,2%</text>
  <text x="640" y="392" font-family="sans-serif" font-size="24" font-weight="bold" fill="#dc2626">• Fraudes detectadas: 0</text>
  <text x="640" y="458" font-family="sans-serif" font-size="20" fill="#64748b">Regra: sempre mostre a prevalência junto da métrica.</text>

  <text x="1216" y="684" text-anchor="end" font-family="sans-serif" font-size="18" fill="#94a3b8">2 / 10</text>
</svg>
```

---

## 2. Barra Proporcional (Parte do Todo)

**Quando usar:** evidenciar desequilíbrio de classes, divisão de orçamento ou composição percentual (`100%`).
**Contiguidade espacial:** nunca use legenda separada por quadradinhos; escreva o rótulo diretamente dentro da barra ou com uma linha apontando para a fatia estreita.

```xml
<rect x="96" y="220" width="1088" height="64" rx="10" fill="#e2e8f0"/>
<rect x="96" y="220" width="1064" height="64" rx="10" fill="#2563eb"/>
<rect x="1160" y="220" width="24" height="64" rx="4" fill="#dc2626"/>
<text x="628" y="260" text-anchor="middle" font-family="sans-serif" font-size="22" font-weight="bold" fill="#ffffff">99,2% Normal</text>
<line x1="1172" y1="284" x2="1172" y2="322" stroke="#dc2626" stroke-width="3"/>
<text x="1184" y="348" text-anchor="end" font-family="sans-serif" font-size="22" font-weight="bold" fill="#dc2626">0,8% Fraude</text>
```

---

## 3. Barras Horizontais Ordenadas (Comparação)

**Quando usar:** comparar tempos, custos, acurácias ou importâncias entre 3 a 6 itens.
**Dica minimalista:** ordene do maior para o menor, coloque o valor numérico direto na ponta da barra (sem precisar de grade de eixo X) e pinte **apenas a barra principal** com a cor de destaque.

```xml
<!-- Barra neutra -->
<text x="96" y="246" font-family="sans-serif" font-size="20" fill="#334155">Modelo A</text>
<rect x="300" y="222" width="420" height="32" rx="6" fill="#cbd5e1"/>
<text x="736" y="246" font-family="monospace" font-size="20" fill="#475569">68%</text>

<!-- Barra destaque -->
<text x="96" y="306" font-family="sans-serif" font-size="20" font-weight="bold" fill="#0f172a">Modelo B</text>
<rect x="300" y="282" width="760" height="32" rx="6" fill="#2563eb"/>
<text x="1076" y="306" font-family="monospace" font-size="20" font-weight="bold" fill="#1e40af">91%</text>
```

---

## 4. Gráfico de Curva / Trade-off (`<path>`)

**Quando usar:** explicar overfitting vs. underfitting, variância vs. viés, ou evolução ao longo do tempo.
**Construção:** use `<path>` com Bézier quadrática (`Q` e `T`) sobre eixos limpos (`stroke="#94a3b8"`) e anote o ponto ótimo diretamente na curva com um `<circle>` e rótulo próximo.

```xml
<!-- Eixos limpos -->
<line x1="140" y1="520" x2="1120" y2="520" stroke="#64748b" stroke-width="2.5"/>
<line x1="140" y1="180" x2="140" y2="520" stroke="#64748b" stroke-width="2.5"/>

<!-- Curva suave (viés) vs curva em U (erro de teste) -->
<path d="M 180 240 Q 480 490, 660 440 T 1060 220" fill="none" stroke="#2563eb" stroke-width="4.5"/>
<circle cx="580" cy="415" r="9" fill="#16a34a"/>
<text x="580" y="392" text-anchor="middle" font-family="sans-serif" font-size="19" font-weight="bold" fill="#166534">Ponto ideal</text>
```

---

## 5. Plano Cartesiano / Fronteira de Decisão 2D

**Quando usar:** mostrar como um modelo ou regra divide duas variáveis contínuas (ex.: *Renda × Atrasos* em árvores, ou regiões de vizinhança no kNN).
**Construção:** retângulos coloridos suaves (`#fee2e2`, `#dcfce7`) para as regiões, linhas de corte (`stroke-width="3.5"`, sólidas ou `stroke-dasharray="8 5"`), pontos (`<circle>`) e eixo Y rotacionado (`transform="rotate(-90 x y)"`).

---

## 6. Matriz 2×2 (Quadrantes)

**Quando usar:** priorização ou classificação em duas dimensões (ex.: *Probabilidade × Impacto* em Riscos, *Complexidade × Explicabilidade*, *Urgência × Importância*).
**Por que funciona:** substitui listas longas por uma visão espacial instantânea de onde agir primeiro.

```xml
<!-- 4 quadrantes limpos em x=340..1060, y=170..570 -->
<rect x="340" y="170" width="350" height="190" rx="10" fill="#fef3c7"/>
<text x="515" y="265" text-anchor="middle" font-family="sans-serif" font-size="22" font-weight="bold" fill="#92400e">Monitorar</text>

<rect x="706" y="170" width="350" height="190" rx="10" fill="#fee2e2" stroke="#dc2626" stroke-width="2.5"/>
<text x="881" y="255" text-anchor="middle" font-family="sans-serif" font-size="22" font-weight="bold" fill="#991b1b">Agir Imediatamente</text>
<text x="881" y="286" text-anchor="middle" font-family="sans-serif" font-size="17" fill="#b91c1c">(Alta Prob. + Alto Impacto)</text>

<rect x="340" y="376" width="350" height="190" rx="10" fill="#f1f5f9"/>
<text x="515" y="472" text-anchor="middle" font-family="sans-serif" font-size="22" fill="#475569">Aceitar / Baixa Prioridade</text>

<rect x="706" y="376" width="350" height="190" rx="10" fill="#dcfce7"/>
<text x="881" y="472" text-anchor="middle" font-family="sans-serif" font-size="22" font-weight="bold" fill="#166534">Mitigar se Necessário</text>
```
