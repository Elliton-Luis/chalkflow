# Padrão de Didática e Retenção de Longo Prazo

Baseado em evidências de **Teoria da Carga Cognitiva (Sweller)**, **Aprendizagem Multimídia (Mayer)**, **Vídeos Educativos Eficazes (Brame)**, **Prática de Recuperação (*Retrieval Practice*)** e **Exemplos Trabalhados (*Worked Examples*)**.

> **Problema que este padrão resolve:** vídeos rápidos e bem desenhados podem gerar a *ilusão de compreensão* na hora, mas o espectador esquece tudo minutos depois se não houver espaço para processar, conectar com o concreto e recuperar a informação ativamente.

---

## 1. Os 5 Pilares Obrigatórios de Todo Vídeo

1. **Concreto antes do Abstrato:** nunca comece pelo jargão técnico ou pela fórmula. Comece por uma situação tangível, física ou cotidiana que o espectador já conhece; só depois dê o nome técnico e a regra geral.
2. **1 Ideia por Cena, Com Tempo Para Respirar:** cada cena deve desenvolver **uma única ideia** em 2 a 4 frases naturais (normalmente `15s a 30s`), explicando o *porquê* e dando um exemplo ou analogia — nunca 1 frase corrida pulando direto para outro assunto.
3. **Exemplo Trabalhado Passo a Passo (*Worked Example*):** ao ensinar um processo, cálculo ou método, mostre o passo a passo em cenas dedicadas em vez de comprimir tudo em um único resumo.
4. **Prática de Recuperação (*Retrieval Practice*) com Pausa Ativa:** pelo menos uma vez no meio do vídeo (e antes da revisão final), faça uma pergunta direta ao espectador e configure `"pausa": 3.5` (em segundos) naquela cena do `roteiro.json`. O silêncio de 3 a 4 segundos força o cérebro a tentar lembrar antes da cena seguinte revelar a resposta.
5. **Retomada Espaçada dentro do Vídeo:** ao introduzir um conceito novo, conecte-o explicitamente ao conceito anterior (*"Lembra da regra X que vimos há pouco? Ela explica exatamente por que..."*).

---

## 2. Arco Estrutural em 6 Movimentos

Adapte a quantidade de cenas ao tema, mantendo esta progressão didática:

1. **Gancho + Problema Real:** mostre uma situação intrigante ou um erro real que desperte curiosidade (*por que isso importa?*).
2. **Intuição Concreta:** construa o modelo mental usando algo familiar, antes de formalizar.
3. **Conceito Formal + Como Funciona:** apresente o termo técnico, o mecanismo e um exemplo trabalhado com calma.
4. **O Que Não É + Confusão Comum:** contraste diretamente o conceito com o erro mais frequente.
5. **Desafio de Recuperação (Pausa Ativa):** lance uma pergunta ou mini-cenário, pause (`"pausa": 3.5`) para o espectador pensar e revele a resposta explicando o raciocínio na cena seguinte.
6. **Síntese Conectada:** feche unindo as peças em um único mapa mental claro.

---

## 3. Ritmo, Pausas e Escrita Para Ouvir

- **Pausa padrão entre cenas:** o renderizador aplica **`1,2s`** de silêncio automático após cada cena (em vez de `0,5s`), dando tempo para a memória de trabalho consolidar o bloco antes do próximo.
- **Pausas personalizadas no `roteiro.json`:** use o campo opcional `"pausa"` (em segundos) na cena quando precisar de mais tempo:
  - `"pausa": 1.2` → padrão entre explicações.
  - `"pausa": 2.0` → após um conceito denso ou revelação importante.
  - `"pausa": 3.5` → após uma pergunta ativa para o espectador pensar.
- **Pontuação respirável:** prefira frases curtas e médias, com vírgulas e pontos finais naturais. Use reticências ou ponto final antes de conclusões importantes para evitar narração corrida.
- **Velocidade da voz:** a voz padrão usa `+4%` (ritmo conversacional claro, sem atropelar a compreensão).
