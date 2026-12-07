# Chalkflow

Protótipo de linha de comando que transforma um texto em um vídeo narrado com cenas simples. Uma IA externa, como Gemini, pode chamar os comandos e editar os arquivos intermediários; nenhuma IA é integrada ao programa.

## Requisitos

- Python 3.10 ou superior.
- FFmpeg e FFprobe; para GPU Intel, FFmpeg com `h264_vaapi` e driver VA-API, ou, para NVIDIA, `h264_nvenc` e driver NVIDIA. `libx264` é usado na opção CPU.
- `rsvg-convert` (librsvg) para converter os SVGs.
- Pacote Python `edge-tts` e conexão à internet para narração. O texto é enviado ao serviço de TTS da Microsoft.
- EasyOCR e PyMuPDF para extração. Na primeira execução do OCR é necessária internet para baixar os modelos; depois o reconhecimento é local e usa CPU.

Instalação em ambiente virtual:

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Primeiro vídeo

Coloque os materiais de origem em `entrada/`. Para reunir todos os arquivos em um único conteúdo intermediário:

```bash
.venv/bin/python src/principal.py extrair
```

O resultado é `intermediarios/extracoes/conteudo_completo.txt`, com cada fonte identificada e as páginas dos PDFs numeradas. Todos os materiais servem de base para **um único vídeo**; o texto reunido ainda deve ser trabalhado em um roteiro didático. Subpastas também são processadas. Se houver formato não suportado, o programa informa quais arquivos precisam de atenção e não grava uma extração incompleta.

Cada arquivo recebe um hash SHA-256. Extrações concluídas ficam no banco local `.dados/extracoes.sqlite3` e são reutilizadas mesmo após reiniciar a aplicação ou renomear o arquivo. Cópias idênticas são identificadas no resultado, mas seu conteúdo não é repetido. A alteração do arquivo ou das opções de OCR produz uma nova extração. Apenas duplicatas byte a byte são detectadas; textos equivalentes em arquivos diferentes não são identificados. Preserve e inclua `.dados/` no backup se quiser manter o histórico; ele não é enviado ao Git porque contém o texto das fontes.

Para extrair apenas um arquivo ou outra pasta:

```bash
.venv/bin/python src/principal.py extrair entrada/material.pdf
```

O resultado fica em `intermediarios/extracoes/material.txt`, identificado por página. O programa extrai o texto selecionável e aplica EasyOCR em páginas escaneadas ou com imagens significativas; texto nativo e trechos adicionais do OCR ficam identificados. Para forçar OCR em todas as páginas, acrescente `--ocr sempre`. É possível indicar `--saida caminho.txt` e `--dpi 300` (100 a 400; padrão 250). O destino não é sobrescrito.

São aceitos PDF, TXT e Markdown em UTF-8, e DOCX. Nos DOCX são extraídos parágrafos e tabelas na ordem do documento; imagens, cabeçalhos e notas não são processados, e a paginação não é inferida. O resultado é material para preparar o roteiro, não um roteiro pronto: confira o original, especialmente fórmulas, tabelas, diagramas, colunas, rotação e texto manuscrito. O OCR pode errar ou duplicar trechos e não interpreta o significado das imagens.

Crie um arquivo UTF-8 com o texto que será narrado. Cada trecho vira uma cena com texto na tela; a duração é determinada pelo áudio. Execute:

```bash
.venv/bin/python src/principal.py criar entrada/roteiro.txt saida_exemplo
```

O resultado será `output/saida_exemplo.mp4`; os arquivos de trabalho ficam em `intermediarios/saida_exemplo/`. Escolha um nome que ainda não exista e substitua `entrada/roteiro.txt` pelo caminho do seu arquivo.

A Intel Arc usa VA-API por padrão. Para NVIDIA, acrescente `--gpu nvidia`; para usar processador, `--gpu cpu`. Para escolher um dispositivo Intel específico, use `--dispositivo /dev/dri/renderD128`. O nome final pode ser alterado com `--nome tema_video`. Falhas de GPU são informadas, sem troca silenciosa para CPU.

## Etapas independentes

```bash
.venv/bin/python src/principal.py preparar entrada/roteiro.txt saida_exemplo
.venv/bin/python src/principal.py narrar saida_exemplo
.venv/bin/python src/principal.py renderizar saida_exemplo
```

Após `preparar`, uma pessoa ou IA pode editar `intermediarios/saida_exemplo/roteiro.json` e os SVGs. O roteiro contém a narração e os caminhos relativos dos arquivos de cada cena. O renderizador aceita SVG e PNG. O comando `narrar` reutiliza áudios existentes: para alterar uma cena, escolha uma nova pasta ou remova manualmente apenas o áudio correspondente antes de executar novamente. A renderização recusa arquivos de saída e intermediários existentes; para uma nova renderização, use outra pasta de trabalho.

A voz padrão é masculina, com velocidade 8% maior (`+8%`) e `1,2` segundo de pausa entre cenas (ajustável por `"pausa"` no `roteiro.json`). Para usar o Magpie-Multilingual, coloque `NVIDIA_API_KEY` no ambiente ou no arquivo `.env` (veja `.env.example`): o texto é enviado ao NVIDIA Build, com vozes `PT-BR.Diego` e `PT-BR.Isabela` por padrão. A renderização pode continuar usando a Intel Arc. Sem chave, usa-se Edge (`pt-BR-AntonioNeural` / `pt-BR-FranciscaNeural`); em caso de falha do Magpie, o programa avisa e usa Edge. `TTS_PROVEDOR=edge` força Edge, e `TTS_PROVEDOR=nvidia` exige uma chave. Para trocar de voz: `narrar saida_exemplo --voz pt-BR-FranciscaNeural`. Áudios existentes são reutilizados e não mudam de voz automaticamente.

## Roteiro didático

Siga o padrão de retenção em [tipos_video/didatica.md](tipos_video/didatica.md): vá do concreto para o abstrato, **permaneça em cada conceito** (repetindo em outro ângulo, dando exemplos e fazendo uma micro-síntese antes de avançar), explique o que o assunto é, o que não é e as confusões comuns, e inclua perguntas com pausa ativa (`"pausa": 3.5`) para prática de recuperação antes da revisão final. Não tente deixar o vídeo excessivamente curto: dê o tempo necessário para o aprendizado real. A estrutura deve ser elaborada no roteiro: o programa não a gera automaticamente.

Quando apropriado, acompanhe um exemplo ao longo da aula, compare conceitos parecidos, proponha perguntas de aplicação e retome a pergunta inicial. Para consultar depois, produza também `intermediarios/<tema>/resumo_estudo.md` seguindo o [modelo](tipos_video/resumo_estudo.md), com referências às fontes. O resumo é preparado por uma pessoa ou IA externa; o programa não o redige automaticamente.

Para exportar o resumo já escrito em Markdown para PDF e EPUB, execute:

```bash
.venv/bin/python src/principal.py exportar-resumo intermediarios/<tema>/resumo_estudo.md
```

Os dois arquivos são criados ao lado do Markdown, sem substituir arquivos existentes. Para gerar apenas um, use `--formato pdf` ou `--formato epub`. A exportação mantém o texto e a estrutura do resumo; não acrescenta nem verifica fatos.

## Tipos de vídeo

Escolha um formato ao pedir a produção do vídeo. As instruções ficam em `tipos_video/`:

- [Explicação comum](tipos_video/explicacao_comum.md): uma voz masculina; é o padrão.
- [Podcast didático](tipos_video/podcast.md): conversa entre uma voz masculina e uma feminina.

Esses arquivos orientam a produção manual ou por uma IA externa; não são opções automáticas do programa. No podcast, as falas de cada voz precisam ser geradas e combinadas separadamente.

## Modelos de imagem e design didático

Os padrões visuais e a matriz de decisão para escolher o melhor formato de cada cena estão em [`modelos_imagem/`](modelos_imagem/README.md). Os modelos mais usados já existem como código: no `roteiro.json`, informe `"modelo"` e `"dados"` e gere os SVGs com `principal.py visuais <pasta>` (veja [modelos_prontos.md](modelos_imagem/modelos_prontos.md)). Ao criar visuais à mão, pesquise e escolha o formato de dados mais claro e memorável para a ideia (sem repetir a fala na tela e variando os modelos entre cenas para evitar monotonia).

O visual básico alterna fundos leves inspirados em folha, cartão e papel. As texturas reutilizáveis estão em `src/texturas.py`; visuais personalizados podem usá-las ou escolher outro fundo conforme o assunto.

## Limites do protótipo

O texto fornecido para criar o vídeo é a própria narração; não há elaboração automática de roteiro, legendas nem animação. O visual padrão é um cartão SVG com texto, não um diagrama gerado por IA. Para usar Excalidraw, exporte o diagrama para SVG ou PNG e coloque seu caminho no roteiro. A criação de diagramas e a orquestração ficam a cargo da IA externa.
