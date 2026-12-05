# Falas, Citações & Destaques Textuais

Modelos para destacar definições memoráveis, perguntas-guia e contrapontos de diálogo sem cair na transcrição da narração.

---

## 1. Regra de Ouro: Não Transcreva a Narração

Segundo [AGENTS.md](../AGENTS.md) e [explicacao_comum.md](../tipos_video/explicacao_comum.md), repetir na tela exatamente o que está sendo falado sobrecarrega o canal visual e reduz a retenção.

- **Fallback automático ([`src/texto.py`](../src/texto.py)):** quando uma cena não é editada após `preparar`, o programa gera um cartão simples com o texto bruto da narração quebrado em até 10 linhas. Use isso apenas como rascunho inicial, substituindo por um dos modelos deste catálogo.

---

## 2. Citação / Máxima Memorável (Fundo Escuro de Impacto)

**Quando usar:** para fechar um bloco ou gravar na memória uma frase-síntese do material de origem.
**Por que funciona:** a inversão de contraste (fundo `#0f172a` ou `#0f3d7a` com texto branco) muda o ritmo visual do vídeo e sinaliza *"preste atenção nisso"*.

```xml
<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720">
  <rect width="1280" height="720" fill="#0f3d7a"/>
  <text x="120" y="230" font-family="sans-serif" font-size="96" font-weight="bold" fill="#3b82f6">“</text>
  <text x="160" y="300" font-family="sans-serif" font-size="38" font-weight="bold" fill="#ffffff">Projetos bem gerenciados não são</text>
  <text x="160" y="356" font-family="sans-serif" font-size="38" font-weight="bold" fill="#ffffff">fruto de sorte — são reflexo de</text>
  <text x="160" y="412" font-family="sans-serif" font-size="38" font-weight="bold" fill="#93c5fd">processos maduros.</text>
  <text x="160" y="486" font-family="sans-serif" font-size="22" fill="#bfdbfe">Aula 07 • Governança em TI</text>
  <text x="1216" y="684" text-anchor="end" font-family="sans-serif" font-size="18" fill="#93c5fd">8 / 9</text>
</svg>
```

---

## 3. Pergunta-Guia (Intuição Antes da Fórmula)

**Quando usar:** antes de apresentar um algoritmo, conceito ou critério técnico, para situar o problema mentalmente.
**Estilo:** pergunta curta centralizada em caixa suave (`#eff6ff`) acompanhada da resposta visual ou do critério técnico logo abaixo.

---

## 4. Contraponto de Diálogo (Formato Podcast)

Para vídeos no formato [podcast.md](../tipos_video/podcast.md), onde duas vozes (`Masculina` e `Feminina`) conversam:

- **Nunca escreva a fala inteira na tela.**
- Mostre **a tese e o contraponto** (ou **a pergunta e o exemplo concreto**) usando duas cores distintas:
  - **Ponto A (ex.: Pergunta / Dúvida comum):** pílula `#dbeafe` (`fill="#1e40af"`), texto curto da dúvida.
  - **Ponto B (ex.: Esclarecimento / Exemplo):** pílula `#f3e8ff` (`fill="#6b21a8"`), esquema visual ou resposta-âncora.

```xml
<!-- Bloco Ponto A -->
<rect x="96" y="180" width="500" height="360" rx="16" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.5"/>
<rect x="128" y="212" width="180" height="36" rx="18" fill="#dbeafe"/>
<text x="218" y="236" text-anchor="middle" font-family="sans-serif" font-size="16" font-weight="bold" fill="#1e40af">DÚVIDA COMUM</text>
<text x="128" y="296" font-family="sans-serif" font-size="26" font-weight="bold" fill="#0f172a">Ideia central da pergunta</text>

<!-- Bloco Ponto B -->
<rect x="684" y="180" width="500" height="360" rx="16" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.5"/>
<rect x="716" y="212" width="210" height="36" rx="18" fill="#f3e8ff"/>
<text x="821" y="236" text-anchor="middle" font-family="sans-serif" font-size="16" font-weight="bold" fill="#6b21a8">EXEMPLO CONCRETO</text>
<text x="716" y="296" font-family="sans-serif" font-size="26" font-weight="bold" fill="#0f172a">Como funciona na prática</text>
```
