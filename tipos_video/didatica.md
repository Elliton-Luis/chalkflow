# Padrão de Didática e Retenção de Longo Prazo

Baseado em evidências de **Teoria da Carga Cognitiva (Sweller)**, **Aprendizagem Multimídia (Mayer)**, **Vídeos Educativos Eficazes (Brame)**, **Prática de Recuperação (*Retrieval Practice*)** e **Exemplos Trabalhados (*Worked Examples*)**.

> **Problema que este padrão resolve:** vídeos rápidos e bem desenhados podem gerar a *ilusão de compreensão* na hora, mas o espectador esquece tudo minutos depois se não houver espaço para processar, conectar com o concreto e recuperar a informação ativamente.

---

## 1. Os 5 Pilares Obrigatórios de Todo Vídeo

1. **Concreto antes do Abstrato:** nunca comece pelo jargão técnico ou pela fórmula. Comece por uma situação tangível, física ou cotidiana que o espectador já conhece; só depois dê o nome técnico e a regra geral.
2. **Permanência no Conceito (Não Atropelar):** nunca empilhe um conceito novo em cima do outro sem fechar o anterior. Para cada ideia importante, cumpra o ciclo completo:
   - **Apresentar** a ideia de forma concreta;
   - **Repetir com outras palavras** (ou por outra analogia);
   - **Dar exemplos concretos** (1 ou 2 casos trabalhados);
   - **Fazer uma micro-síntese** (*"Em resumo, até aqui..."*) antes de passar para o próximo conceito.
3. **Exemplo Trabalhado Passo a Passo (*Worked Example*):** ao ensinar um processo, cálculo ou método, mostre o passo a passo em cenas dedicadas em vez de comprimir tudo em um único resumo. Sempre que fizer sentido, apresente um exemplo concreto na abertura e retome-o ao longo da aula, aplicando cada conceito e mostrando como a situação evolui. Não force o mesmo exemplo quando ele distorcer o assunto; apresente suas limitações e use outro quando necessário.
4. **Prática de Recuperação (*Retrieval Practice*) com Pausa Ativa:** pelo menos uma vez no meio do vídeo (e antes da revisão final), apresente uma situação concreta e pergunte como aplicar uma ideia, não apenas sua definição. Configure `"pausa": 3.5` (em segundos) naquela cena do `roteiro.json`, ou mais tempo quando o raciocínio exigir. Em seguida, apresente a resposta e explique por que ela funciona e, quando útil, por que uma alternativa comum não funciona.
5. **Retomada Espaçada dentro do Vídeo:** ao introduzir um conceito novo, conecte-o explicitamente ao conceito anterior (*"Lembra da regra X que vimos há pouco? Ela explica exatamente por que..."*).

---

## 2. Arco Estrutural em 6 Movimentos

Adapte a quantidade de cenas ao tema, mantendo esta progressão didática:

1. **Gancho + Problema Real:** mostre uma situação intrigante ou um erro real que desperte curiosidade (*por que isso importa?*).
2. **Intuição Concreta:** construa o modelo mental usando algo familiar, antes de formalizar.
3. **Conceito Formal + Como Funciona:** apresente o termo técnico, o mecanismo e um exemplo trabalhado com calma.
4. **O Que Não É + Confusão Comum:** contraste diretamente o conceito com o erro mais frequente. Quando houver conceitos parecidos, compare-os pelos mesmos critérios e mostre um exemplo que diferencie os dois, sem criar uma equivalência falsa.
5. **Desafio de Recuperação (Pausa Ativa):** lance uma pergunta ou mini-cenário, pause (`"pausa": 3.5`) para o espectador pensar e revele a resposta explicando o raciocínio na cena seguinte.
6. **Síntese Conectada:** retome a pergunta ou situação da abertura, mostre como os conceitos apresentados respondem a ela e feche unindo as peças em um único mapa mental claro.

---

## 3. Ritmo, Pausas e Escrita Para Ouvir

- **Tempo necessário para aprender (não encurtar à força):** nunca corte explicações, exemplos ou micro-sínteses apenas para deixar o vídeo curto. O critério não é bater um limite artificial de minutos, mas garantir que cada conceito tenha o tempo necessário para ser compreendido e retido com calma.
- **Pausa padrão entre cenas:** o renderizador aplica **`1,2s`** de silêncio automático após cada cena (em vez de `0,5s`), dando tempo para a memória de trabalho consolidar o bloco antes do próximo.
- **Pausas personalizadas no `roteiro.json`:** use o campo opcional `"pausa"` (em segundos) na cena quando precisar de mais tempo:
  - `"pausa": 1.2` → padrão entre explicações.
  - `"pausa": 2.0` → após um conceito denso ou revelação importante.
  - `"pausa": 3.5` → após uma pergunta ativa para o espectador pensar.
- **Pontuação respirável:** prefira frases curtas e médias, com vírgulas e pontos finais naturais. Use reticências ou ponto final antes de conclusões importantes para evitar narração corrida.
- **Velocidade da voz:** a voz padrão usa `+8%` (ritmo ágil e envolvente; a clareza e a retenção vêm de **ficar no conceito, repetir, exemplificar e resumir** + pausas entre cenas, não de arrastar a fala).
- **Imagem sem competição de leitura:** o slide não deve ter parágrafos para o espectador ler enquanto ouve a fala. Use rótulos de 1 a 4 palavras com **os mesmos termos** pronunciados no áudio e, somente quando falar de algo físico/concreto em que visualizar importa, ilustrações SVG reais ([`modelos_imagem/ilustracoes_reais.md`](../modelos_imagem/ilustracoes_reais.md)).

## 4. Resumo de estudo

Para cada vídeo, prepare também `intermediarios/<tema>/resumo_estudo.md`, seguindo [resumo_estudo.md](resumo_estudo.md). Registre conceitos essenciais, o exemplo acompanhado, comparações, perguntas de aplicação com respostas e fontes verificáveis. Esse arquivo apoia o estudo posterior sem colocar material de trabalho em `output/`.
