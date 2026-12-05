# Blocos de Ideias & Estrutura Conceitual

Modelos minimalistas para organizar conceitos sem poluir a tela com caixas aninhadas ou bordas pesadas.

---

## 1. Cartão Tipográfico Minimalista (Foco Único)

**Quando usar:** abrir um módulo, apresentar uma tese central ou explicar uma definição simples que precisa de respiro.
**Por que funciona:** usa espaço negativo generoso e uma barra de destaque lateral (`6px`) no lugar de múltiplas bordas.

```xml
<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720">
  <rect width="1280" height="720" fill="#f8fafc"/>
  <text x="96" y="130" font-family="sans-serif" font-size="20" font-weight="bold" fill="#2563eb">CONCEITO-CHAVE</text>
  <rect x="96" y="170" width="6" height="220" rx="3" fill="#2563eb"/>
  <text x="132" y="232" font-family="sans-serif" font-size="44" font-weight="bold" fill="#0f172a">Título curto que resume</text>
  <text x="132" y="290" font-family="sans-serif" font-size="44" font-weight="bold" fill="#0f172a">a ideia principal da cena</text>
  <text x="132" y="362" font-family="sans-serif" font-size="24" fill="#475569">Subtítulo curto com o mecanismo ou consequência prática.</text>
  <text x="1216" y="684" text-anchor="end" font-family="sans-serif" font-size="18" fill="#94a3b8">1 / 8</text>
</svg>
```

---

## 2. Contraste Assimétrico em 2 Colunas

**Quando usar:** *O que é vs. O que não é*, *Mito vs. Realidade*, *Antes vs. Depois*, *Problema vs. Solução*.
**Design limpo:** em vez de bordas grossas em volta de tudo, use fundo branco com borda sutil `#e2e8f0` e apenas uma faixa superior colorida (`height="6"`).

```xml
<!-- Esquerda (Positivo / Realidade) -->
<rect x="64" y="152" width="556" height="476" rx="14" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.5"/>
<rect x="64" y="152" width="556" height="8" rx="4" fill="#16a34a"/>
<text x="100" y="212" font-family="sans-serif" font-size="26" font-weight="bold" fill="#166534">✓ O QUE É</text>
<text x="100" y="272" font-family="sans-serif" font-size="22" font-weight="bold" fill="#0f172a">1. Ideia curta em destaque</text>
<text x="100" y="306" font-family="sans-serif" font-size="18" fill="#475569">Explicação objetiva em uma linha.</text>

<!-- Direita (Negativo / Confusão) -->
<rect x="660" y="152" width="556" height="476" rx="14" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.5"/>
<rect x="660" y="152" width="556" height="8" rx="4" fill="#dc2626"/>
<text x="696" y="212" font-family="sans-serif" font-size="26" font-weight="bold" fill="#991b1b">✕ O QUE NÃO É</text>
<text x="696" y="272" font-family="sans-serif" font-size="22" font-weight="bold" fill="#0f172a">Erro comum a evitar</text>
<text x="696" y="306" font-family="sans-serif" font-size="18" fill="#475569">Por que essa confusão acontece na prática.</text>
```

---

## 3. Hub & Spoke (Conceito Central + Satélites)

**Quando usar:** explicar 1 conceito central (ou área integradora) que coordena 4 a 6 dimensões ao redor.
**Por que funciona:** quebra a monotonia das grades retangulares e mostra conexão direta.

```xml
<!-- Linhas radiais ligando o centro aos satélites -->
<line x1="640" y1="380" x2="290" y2="230" stroke="#cbd5e1" stroke-width="3"/>
<line x1="640" y1="380" x2="990" y2="230" stroke="#cbd5e1" stroke-width="3"/>
<line x1="640" y1="380" x2="290" y2="530" stroke="#cbd5e1" stroke-width="3"/>
<line x1="640" y1="380" x2="990" y2="530" stroke="#cbd5e1" stroke-width="3"/>

<!-- Núcleo central -->
<circle cx="640" cy="380" r="108" fill="#0f3d7a"/>
<text x="640" y="374" text-anchor="middle" font-family="sans-serif" font-size="24" font-weight="bold" fill="#ffffff">NÚCLEO</text>
<text x="640" y="404" text-anchor="middle" font-family="sans-serif" font-size="16" fill="#bfdbfe">Coordena o todo</text>

<!-- Satélites (4 cartões limpos nos cantos) -->
<rect x="96" y="176" width="280" height="108" rx="12" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.5"/>
<text x="120" y="220" font-family="sans-serif" font-size="20" font-weight="bold" fill="#1e3a8a">Dimensão 1</text>
<text x="120" y="250" font-family="sans-serif" font-size="16" fill="#475569">Papel objetivo no sistema.</text>
```

---

## 4. Grade Limpa (`2×2` ou `3×3`)

**Quando usar:** revisão de 4 pilares ou apresentação de 6 a 9 componentes equivalentes.
**Regra de simplicidade:** evite repetir cabeçalhos dentro de cada célula; use um número grande ou acento colorido à esquerda do título.

- **Grade 2×2:** `x="64"` e `x="660"` (`width="556"`), `y="148"` e `y="356"` (`height="180"`).
- **Grade 3×3:** `x="64"`, `x="456"`, `x="848"` (`width="368"`), alturas `130px` com vão de `24px`.

---

## 5. Tabela Minimalista (Sem Grades Pesadas)

**Quando usar:** comparar 3 a 5 alternativas por 3 a 4 critérios objetivos.
**Design moderno:** remova todas as linhas verticais; use apenas linhas horizontais finas (`#e2e8f0`) e destaque **apenas a coluna ou linha vencedora/crítica**.

```xml
<rect x="64" y="140" width="1152" height="52" rx="10" fill="#0f3d7a"/>
<text x="96" y="173" font-family="sans-serif" font-size="19" font-weight="bold" fill="#ffffff">Critério / Item</text>
<text x="420" y="173" font-family="sans-serif" font-size="19" font-weight="bold" fill="#ffffff">Atributo A</text>
<text x="760" y="173" font-family="sans-serif" font-size="19" font-weight="bold" fill="#ffffff">Atributo B</text>

<!-- Linha 1 sem caixa fechada, apenas divisória horizontal -->
<text x="96" y="238" font-family="sans-serif" font-size="20" font-weight="bold" fill="#0f172a">Opção 1</text>
<text x="420" y="238" font-family="sans-serif" font-size="19" fill="#475569">Valor neutro</text>
<text x="760" y="238" font-family="sans-serif" font-size="19" font-weight="bold" fill="#16a34a">Destaque positivo</text>
<line x1="64" y1="264" x2="1216" y2="264" stroke="#e2e8f0" stroke-width="1.5"/>
```

---

## 6. Checklist / Boas Práticas (Lista Escaneável)

**Quando usar:** encerramento prático com 3 a 5 verificações que a pessoa precisa lembrar.
**Dica:** alinhe tudo à esquerda com ícones `✓` verdes em pílulas ou texto direto, mantendo bastante espaço em branco à direita ou um bloco lateral único de resumo.
