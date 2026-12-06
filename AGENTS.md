# Orientações para videoaulas

- Ao elaborar roteiros, siga obrigatoriamente `tipos_video/didatica.md`: comece pelo concreto antes do abstrato, **permaneça em cada conceito** (apresente, repita em outro ângulo, dê exemplos concretos e faça uma micro-síntese antes de avançar), inclua pelo menos uma pergunta com pausa ativa (`"pausa": 3.5` no `roteiro.json`) para prática de recuperação e conecte os conceitos ao longo do vídeo. Aborde o que o assunto é, o que não é, confusões comuns e exemplos concretos.
- Crie explicações didáticas e visuais apropriados ao conteúdo, sem simplesmente repetir a narração na tela.
- Antes de gerar os visuais das cenas, consulte `modelos_imagem/` e pesquise/reflita sobre qual é o formato de dados mais simples, bonito e memorável para explicar cada ideia (gráfico, fluxo, matriz, contraste, número-herói, etc.). Varie os modelos entre cenas consecutivas para evitar monotonia e foque na didática do conceito, nunca em enfeites.
- Escreva para ser ouvido, com pontuação natural e pausas adequadas para respiração cognitiva. A narração padrão usa voz masculina levemente acelerada (`+8%`, com `1,2s` de pausa padrão entre cenas).
- Consulte `tipos_video/` para seguir o formato escolhido. Quando o usuário não escolher um tipo, use `tipos_video/explicacao_comum.md`; para podcast, use `tipos_video/podcast.md`.
- Vídeos finais vão em `output/`; arquivos de trabalho, em `intermediarios/`. Não integre IA ao programa sem solicitação.
- Ao usar vários materiais de `entrada/`, considere-os em conjunto para um único vídeo, preservando a identificação das fontes e páginas na extração.
