# Fluxos, Processos & Hierarquias

Modelos para explicar ordem no tempo, ciclos contínuos, decisões condicionais e pontes entre estratégia e operação.

---

## 1. Linha do Tempo Horizontal (3 a 5 etapas)

**Quando usar:** mostrar progressão cronológica, fases de um projeto ou passo a passo de um caso prático.
**Regra de leitura:** esquerda para a direita, com número da etapa no topo de cada bloco e setas curtas entre eles.

```xml
<!-- Exemplo de bloco de etapa (repetir com espaçamento uniforme) -->
<rect x="64" y="220" width="212" height="250" rx="14" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.5"/>
<rect x="64" y="220" width="212" height="46" rx="14" fill="#2563eb"/>
<rect x="64" y="250" width="212" height="16" fill="#2563eb"/>
<text x="170" y="251" text-anchor="middle" font-family="sans-serif" font-size="19" font-weight="bold" fill="#ffffff">1. Iniciação</text>
<text x="84" y="304" font-family="sans-serif" font-size="17" fill="#1e293b">• Escopo inicial</text>
<text x="84" y="334" font-family="sans-serif" font-size="17" fill="#1e293b">• Stakeholders</text>
```

---

## 2. Ciclo Contínuo / Processo Envolvente

**Quando usar:** quando uma etapa não fica só no meio da fila, mas **acompanha o processo inteiro** (ex.: *Monitoramento e Controle* no PMBOK, ou *Avaliação Contínua*).
**Construção:** desenhe uma moldura tracejada (`stroke-dasharray="10,6"`) ao redor das etapas sequenciais, com uma pílula destacada na borda superior da moldura.

```xml
<rect x="64" y="140" width="1152" height="350" rx="18" fill="#ffffff" stroke="#0284c7" stroke-width="3" stroke-dasharray="10,6"/>
<rect x="380" y="120" width="520" height="40" rx="20" fill="#0284c7"/>
<text x="640" y="147" text-anchor="middle" font-family="sans-serif" font-size="20" font-weight="bold" fill="#ffffff">PROCESSO CONTÍNUO DE CONTROLE</text>
```

---

## 3. Árvore de Decisão / Fluxograma Condicional

**Quando usar:** explicar regras `Se / Então`, diagnósticos ou árvores de decisão.
**Construção:** nó raiz centralizado, ramos diagonais (`<line>`) com rótulo `Sim` (`#16a34a`) e `Não` (`#dc2626`) próximos à linha, terminando em nós folha coloridos (verde para aprovação/sucesso, vermelho para negação/alerta).

---

## 4. Camadas Empilhadas (Estratégia → Operação)

**Quando usar:** mostrar alinhamento entre níveis (ex.: *Governança de TI* no topo, *PMBOK* no meio como ponte, *Valor ao Negócio* na base).
**Por que funciona:** deixa visualmente óbvio quem define as regras e quem executa.

```xml
<rect x="120" y="140" width="1040" height="124" rx="14" fill="#1e3a8a"/>
<text x="160" y="188" font-family="sans-serif" font-size="25" font-weight="bold" fill="#ffffff">CAMADA ESTRATÉGICA (O Quê / Por Quê)</text>
<text x="160" y="224" font-family="sans-serif" font-size="18" fill="#dbeafe">Políticas, princípios e responsabilidades.</text>

<line x1="640" y1="264" x2="640" y2="304" stroke="#0f3d7a" stroke-width="4"/>
<polygon points="628,298 652,298 640,316" fill="#0f3d7a"/>

<rect x="120" y="320" width="1040" height="124" rx="14" fill="#ffffff" stroke="#0284c7" stroke-width="2.5"/>
<text x="160" y="368" font-family="sans-serif" font-size="25" font-weight="bold" fill="#0369a1">CAMADA TÁTICA / PONTE (O Como)</text>
<text x="160" y="404" font-family="sans-serif" font-size="18" fill="#334155">Práticas de execução, controle e prestação de contas.</text>
```

---

## 5. Ponte / Transformação (Entrada → Mecanismo → Saída)

**Quando usar:** explicar como um método ou pipeline transforma dados/requisitos brutos em resultado.
**Geometria:** 3 blocos horizontais (`width="310"` cada) com setas largas entre eles:
1. **Entrada** (fundo neutro `#f1f5f9`)
2. **Mecanismo / Regra** (destaque azul `#eff6ff` com borda `#2563eb`)
3. **Resultado** (verde `#16a34a` com texto branco)

---

## 6. Mini-esquemas Técnicos (Ícones Estruturais)

Quando precisar ilustrar várias ferramentas na mesma cena sem escrever parágrafos, desenhe esquemas mínimos dentro de cada cartão:

- **EAP (WBS):** 1 retângulo topo ligado em `T` invertido a 2 retângulos filhos.
- **Diagrama de Gantt:** 3 barras horizontais deslocadas para a direita + linha vertical tracejada de dependência.
- **Matriz RACI:** grade `2×2` de pílulas (`R`, `A`, `C`, `I`) em `#f3e8ff`.
