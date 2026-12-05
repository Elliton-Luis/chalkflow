# Videoaulas longas com IA

## Ideia

Criar uma ferramenta que transforme livros, artigos e anotações em videoaulas aprofundadas em português, combinando inteligência artificial, narração por texto para fala (TTS) e diagramas editáveis no Excalidraw.

A proposta é oferecer mais controle sobre a profundidade, a duração e os arquivos gerados, sem depender dos limites de duração de serviços existentes. O objetivo é produzir vídeos de altíssima qualidade por um custo baixo.

## Experiência desejada

O usuário fornece uma ou mais fontes e escolhe o nível de profundidade:

- **Visão geral:** principais ideias do material.
- **Aprofundado:** conceitos, exemplos e relações entre ideias.
- **Estudo completo:** explicação detalhada, capítulo por capítulo.

Por exemplo: “Explique este livro inteiro em português, no modo estudo completo”. O sistema organiza o conteúdo em quantos capítulos forem necessários.

## Conteúdo confiável

- Aceitar livros, artigos, anotações e outros materiais.
- Identificar conceitos importantes e suas relações.
- Associar afirmações às fontes e, quando possível, aos trechos correspondentes.
- Distinguir informações da fonte de interpretações da IA.
- Indicar quando a fonte não oferece informação suficiente, evitando invenções.

## Qualidade didática

- Adaptar a explicação ao público iniciante, intermediário ou avançado.
- Apresentar ideias em uma sequência lógica e compreensível.
- Explicar o que é, o que não é, confusões comuns e exemplos concretos, adaptando a sequência ao tema.
- Usar exemplos, analogias e aplicações práticas relevantes.
- Retomar conceitos importantes sem repetição excessiva.
- Oferecer resumos, revisões e perguntas ao final dos capítulos.
- Garantir que a duração extra acrescente profundidade, em vez de enrolação.

## Narração

- Gerar áudio em português com voz clara e natural.
- Ajustar ritmo, pausas e pronúncia de termos técnicos e nomes.
- Permitir corrigir e regenerar trechos individualmente.
- Considerar múltiplas vozes quando isso melhorar a explicação.
- Avaliar o **Piper**, que pode rodar localmente, como opção gratuita de TTS. A qualidade da voz em português precisa ser testada.

## Diagramas e vídeo

- Criar diagramas editáveis em `.excalidraw` para ilustrar os conceitos.
- Mostrar os elementos progressivamente, sincronizados com a narração.
- Usar mapas conceituais, linhas do tempo, comparações e fluxogramas quando apropriado.
- Destacar visualmente a ideia que está sendo explicada.
- Manter textos curtos, boa legibilidade e estilo visual consistente.
- Gerar legendas sincronizadas.

O Excalidraw seria a ferramenta para representar os diagramas; ainda é necessário definir como animá-los e combiná-los com áudio e legendas no vídeo final.

## Vídeos longos ou contínuos

“Infinito” significa poder continuar gerando capítulos conforme necessário, sem precisar produzir um vídeo gigantesco de uma só vez.

- Dividir o material em capítulos e trechos independentes.
- Registrar o que já foi explicado para reduzir repetições e contradições.
- Gerar, revisar e corrigir cada capítulo separadamente.
- Unir capítulos em um vídeo longo ou publicá-los como playlist.
- Permitir continuar de onde parou e aprofundar assuntos sob demanda.
- Criar versões curtas ou longas a partir das mesmas fontes.

## Custo e eficiência

- Priorizar ferramentas gratuitas e locais quando atenderem à qualidade desejada.
- Avaliar modelos locais ou baratos para tarefas simples e modelos mais capazes para tarefas difíceis.
- Reaproveitar conteúdo extraído, roteiros, áudios e diagramas.
- Regenerar somente os trechos alterados.
- Medir custo, tempo de geração e recursos utilizados por capítulo.

Ferramentas locais também têm custo de processamento, energia e tempo. Serviços externos podem cobrar pelo uso.

## Verificação de qualidade

Antes de finalizar cada capítulo, conferir se:

1. As afirmações importantes estão apoiadas nas fontes.
2. O roteiro é claro, aprofundado e não repetitivo.
3. O áudio é compreensível e pronuncia corretamente os termos principais.
4. Os diagramas correspondem ao que está sendo narrado.
5. Áudio, imagens e legendas estão sincronizados.

## Primeiro experimento

Escolher um capítulo curto e produzir uma videoaula de **3 a 5 minutos**, com roteiro fundamentado na fonte, narração em português e diagramas sincronizados. Avaliar qualidade, tempo e custo antes de expandir para vídeos longos.

## Questões em aberto

- Quais formatos de entrada serão atendidos primeiro?
- Qual modelo de IA oferecerá a melhor relação entre qualidade e custo?
- Qual voz em português terá qualidade suficiente para narrações longas?
- Como transformar diagramas do Excalidraw em animações sincronizadas?
- Quais etapas precisam de revisão humana antes da publicação?
