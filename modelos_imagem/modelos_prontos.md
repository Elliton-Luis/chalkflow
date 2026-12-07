# Modelos Prontos (só escreva os dados)

Para economizar tempo e tokens, os modelos mais usados já existem como código em [`src/modelos.py`](../src/modelos.py). Em vez de escrever o SVG inteiro, a cena no `roteiro.json` informa apenas `modelo` e `dados`, e o programa desenha:

```json
{
  "texto": "…narração da cena…",
  "modelo": "contraste",
  "dados": {
    "titulo": "PMBOK: O Que É e O Que Não É",
    "sim_titulo": "O QUE É", "sim": ["Guia de boas práticas", "Projeto = início e fim"],
    "nao_titulo": "O QUE NÃO É", "nao": ["Receita rígida", "Substituto do COBIT"]
  }
}
```

```bash
.venv/bin/python src/principal.py visuais minha_pasta          # gera os SVGs; não sobrescreve existentes
.venv/bin/python src/principal.py visuais minha_pasta --sobrescrever
```

`visual` e `audio` são preenchidos automaticamente (`cena_NNN.svg` / `.mp3`). Textos são escapados sozinhos (`&`, `<`, `>`). Para ajustar uma cena, altere só os `dados` e rode com `--sobrescrever`.

## Modelos disponíveis e campos

| `modelo` | Quando usar | Campos de `dados` |
| --- | --- | --- |
| `capa` | Abertura ou virada de tema | `tag`, `linha1`, `linha2`, `sub`, `cor` (opcional) |
| `contraste` | O que é / o que não é, antes / depois | `titulo`, `sim_titulo`, `sim` (até 4), `nao_titulo`, `nao` (até 4) |
| `pergunta` | Dúvida do ouvinte, pedido de tradução | `titulo`, `rotulo`, `linha1`, `linha2`, `pilula_fundo`/`pilula_cor` (opcionais) |
| `pausa` | Pergunta de recuperação (use `"pausa": 3.5` na cena) | `linhas` (3), `rotulo` (opcional) |
| `ponte` | Entrada → mecanismo → saída | `titulo`, `blocos` (3 × `{titulo, sub}`) |
| `camadas` | Níveis ou engrenagem completa | `titulo`, `itens` (até 5 textos) |
| `grade` | 4 pilares ou síntese | `titulo`, `itens` (4 × `{titulo, sub}`) |
| `numero` | Um número que precisa ser lembrado | `titulo`, `numero`, `legenda`, `lado_titulo`, `lado` (até 4), `cor`, `tamanho` |
| `tabela` | Comparar itens por critérios | `titulo`, `colunas`, `linhas` (até 5), `destaque` (índice da linha) |
| `citacao` | Frase-síntese de fechamento | `linhas` (até 3), `fonte` |

## Quando fugir dos modelos

Os modelos cobrem a maioria das cenas. Para um visual específico (gráfico de curva, plano cartesiano, árvore de decisão, ilustração física), escreva o SVG à mão seguindo [README.md](README.md) e deixe a cena sem `modelo` com `visual` apontando para o arquivo. As duas formas podem conviver no mesmo roteiro.

## Limites

- Os textos não quebram linha automaticamente: mantenha rótulos curtos (1 a 4 palavras nos títulos de bloco, até uns 45 caracteres nas linhas de 34 pt ou menos).
- Para um modelo novo, adicione uma função em `src/modelos.py` e registre-a em `MODELOS`.
