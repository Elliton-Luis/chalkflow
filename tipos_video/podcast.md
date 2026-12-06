# Podcast didático (Conversa Real, Não Seminário)

Use este formato quando o usuário pedir podcast ou uma explicação em diálogo. Siga também os princípios de retenção de [didatica.md](didatica.md).

> **Erro proibido — Seminário de duas pessoas:** nunca escreva duas palestras alternadas em que a Voz A recita um parágrafo de slide e a Voz B recita o parágrafo seguinte (*"Além disso..."*, *"Para evitar falhas..."*). Podcast é conversa viva: tem estranhamento, reação, interrupção leve, tradução de jargão e descoberta conjunta.

---

## 1. Perfil dos Participantes (Papéis Assimétricos)

- **Guia Curioso (ex.: `pt-BR-AntonioNeural`):** traz o fio condutor, os dados reais, as histórias e os mecanismos. Explica como quem conta algo fascinante a um amigo, nunca como professor lendo apostila.
- **Cético / Voz do Ouvinte (ex.: `pt-BR-FranciscaNeural`):** representa quem está ouvindo. Questiona o óbvio, estranha resultados, arrisca palpites errados, pede para *"traduzir para o português"* e traduz o conceito técnico para uma analogia do dia a dia.

*(Os papéis podem se inverter pontualmente quando quem estava em dúvida conecta os pontos e traz um exemplo melhor, mas a tensão entre **quem explica** e **quem questiona/testa** deve existir o tempo todo.)*

---

## 2. Tom, Ritmo e Oralidade

- **Turnos curtos e dinâmicos:** prefira falas de **1 a 3 frases** que provoquem resposta imediata, evitando monólogos longos.
- **Reações humanas antes da explicação:** comece respostas com reações naturais (*"Espera aí..."*, *"Sério isso?"*, *"Calma, traduz!"*, *"Ah, então é por isso que..."*, *"Faz sentido, mas..."*).
- **Linguagem falada brasileira natural:** use contrações leves e pontuação expressiva (`?`, `!`, `...`, `—`) para a voz TTS soar conversacional no ritmo `+8%`.
- **Permanência no conceito:** não pule de tópico a cada fala. Fique no mesmo conceito por **3 a 5 trocas**:
  1. Um traz o gancho ou problema cotidiano;
  2. O outro estranha ou dá um palpite comum (e errado);
  3. O guia corrige com uma analogia concreta;
  4. Dão um exemplo real;
  5. Quem perguntou resume com as próprias palavras (*"Então você tá dizendo que..."*) antes de avançar.
- **Fio condutor:** quando adequado, volte ao mesmo exemplo ao longo do diálogo, compare conceitos semelhantes e encerre respondendo à pergunta inicial. Lance ao ouvinte uma situação de aplicação, dê tempo para pensar e explique a resposta. Prepare também o [resumo de estudo](resumo_estudo.md).

---

## 3. Os 5 Tipos de Perguntas Obrigatórias no Roteiro

1. **Gancho cotidiano (abertura):** *"Você já reparou que...?"* / *"Como é que...?"*
2. **Pedido de tradução (anti-jargão):** *"Espera, o que significa isso na prática?"*
3. **Teste cético (contraexemplo):** *"Tá, mas se é assim, por que não acontece X?"*
4. **Pergunta aberta ao ouvinte (com `"pausa": 3.5`):** um dos hosts pergunta ao outro *e ao ouvinte* (*"E aí, se você tivesse que chutar, quantos você diria?"*), dando 3,5 segundos para pensar antes da resposta.
5. **Checagem de compreensão (síntese):** *"Deixa eu ver se entendi: no fim das contas, é..."*

---

## 4. Exemplo de Dinâmica Certa vs. Errada

```text
❌ Errado (Seminário):
Masculina: O GPS usa trilateração para calcular a posição por meio de distâncias.
Feminina: Além disso, são necessários quatro satélites para corrigir o erro do relógio.

✓ Certo (Podcast):
Feminina: Espera... todo mundo chama isso de triangulação, né? Tipo medir ângulos?
Masculina: Todo mundo fala isso, mas tá errado! O GPS não mede ângulo nenhum, ele mede distância. É trilateração.
Feminina: Calma, traduz. Como ele sabe a distância se ele nem conversa com o satélite?
Masculina: Boa! Ele faz uma conta de tempo. E é aí que entra um truque bem esperto...
```

---

## 5. Narração e Cenas

- Use voz masculina `pt-BR-AntonioNeural` e feminina `pt-BR-FranciscaNeural` em `+8%`, com `1,2s` de pausa padrão entre cenas (ou `"pausa": 3.5` nas perguntas abertas ao ouvinte).
- Dê a cada voz apenas o texto da sua fala, sem narrar os rótulos dos participantes.
- Use visuais de [modelos_imagem/](../modelos_imagem/README.md) que esclareçam o ponto discutido (especialmente o *Contraponto de Diálogo* em [falas_citacoes.md](../modelos_imagem/falas_citacoes.md)), nunca uma transcrição da conversa.
- O programa ainda não alterna vozes automaticamente no `narrar`: gere cada áudio com a respectiva voz (chamando `narracao.narrar`) antes de rodar `renderizar`.
