import argparse
import json
import subprocess
import sys
from pathlib import Path

from modelos import renderizar_modelo
from narracao import narrar
from renderizacao import renderizar
from texto import criar_svg, dividir


def preparar(entrada, pasta):
    texto = Path(entrada).read_text(encoding='utf-8')
    cenas = dividir(texto)
    pasta = Path(pasta)
    pasta.mkdir(parents=True, exist_ok=False)
    roteiro = {'versao': 1, 'cenas': []}
    for indice, trecho in enumerate(cenas, 1):
        visual = f'cena_{indice:03}.svg'
        audio = f'cena_{indice:03}.mp3'
        (pasta / visual).write_text(criar_svg(trecho, indice, len(cenas)), encoding='utf-8')
        roteiro['cenas'].append({'texto': trecho, 'visual': visual, 'audio': audio})
    (pasta / 'roteiro.json').write_text(json.dumps(roteiro, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return pasta


def narrar_cenas(pasta, voz):
    pasta = Path(pasta)
    roteiro = json.loads((pasta / 'roteiro.json').read_text(encoding='utf-8'))
    for cena in roteiro['cenas']:
        destino = pasta / cena['audio']
        if destino.exists():
            print(f'Áudio existente, reutilizado: {destino}')
            continue
        print(f'Gerando {destino}...', flush=True)
        try:
            narrar(cena['texto'], destino, cena.get('voz', voz))
        except (OSError, subprocess.CalledProcessError):
            # O adaptador pode deixar um arquivo incompleto ao falhar.
            destino.unlink(missing_ok=True)
            raise


def gerar_visuais(pasta, sobrescrever=False):
    pasta = Path(pasta)
    caminho = pasta / 'roteiro.json'
    roteiro = json.loads(caminho.read_text(encoding='utf-8'))
    cenas = roteiro['cenas']
    for indice, cena in enumerate(cenas, 1):
        if 'modelo' not in cena:
            continue
        cena.setdefault('visual', f'cena_{indice:03}.svg')
        cena.setdefault('audio', f'cena_{indice:03}.mp3')
        destino = pasta / cena['visual']
        if destino.exists() and not sobrescrever:
            print(f'Visual existente, mantido: {destino}')
            continue
        destino.write_text(renderizar_modelo(cena['modelo'], cena.get('dados', {}), indice, len(cenas)), encoding='utf-8')
        print(f'Visual gerado ({cena["modelo"]}): {destino}')
    caminho.write_text(json.dumps(roteiro, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description='Protótipo local de vídeo a partir de texto.')
    comandos = parser.add_subparsers(dest='comando', required=True)
    for nome in ('criar', 'preparar'):
        comando = comandos.add_parser(nome)
        comando.add_argument('texto', help='Arquivo de texto UTF-8')
        comando.add_argument('pasta', help='Nova pasta para os resultados')
        if nome == 'criar':
            comando.add_argument('--voz', default='pt-BR-AntonioNeural')
            adicionar_renderizacao(comando)
    comando = comandos.add_parser('narrar')
    comando.add_argument('pasta')
    comando.add_argument('--voz', default='pt-BR-AntonioNeural')
    comando = comandos.add_parser('visuais', help='Gera SVGs a partir dos modelos em roteiro.json')
    comando.add_argument('pasta')
    comando.add_argument('--sobrescrever', action='store_true')
    comando = comandos.add_parser('renderizar')
    comando.add_argument('pasta')
    adicionar_renderizacao(comando)
    comando = comandos.add_parser('extrair', help='Extrai e reúne os materiais com OCR local')
    comando.add_argument('arquivo', nargs='?', help='Arquivo ou pasta; padrão: entrada/')
    comando.add_argument('--saida', help='Caminho de saída .txt (não sobrescreve)')
    comando.add_argument('--ocr', choices=('auto', 'sempre'), default='auto')
    comando.add_argument('--dpi', type=int, default=250)
    comando = comandos.add_parser('exportar-resumo', help='Converte um resumo Markdown para PDF e/ou EPUB')
    comando.add_argument('arquivo', help='Arquivo resumo_estudo.md')
    comando.add_argument('--formato', choices=('pdf', 'epub', 'ambos'), default='ambos')
    args = parser.parse_args()
    try:
        if args.comando == 'extrair':
            from extracao import salvar
            raiz = Path(__file__).resolve().parent.parent
            origem = Path(args.arquivo) if args.arquivo else raiz / 'entrada'
            nome = 'conteudo_completo' if origem.is_dir() else origem.stem
            destino = Path(args.saida) if args.saida else raiz / 'intermediarios' / 'extracoes' / (nome + '.txt')
            print(f'Texto extraído: {salvar(origem, destino, args.ocr, args.dpi)}')
            return 0
        if args.comando == 'exportar-resumo':
            from exportar_resumo import exportar
            formatos = ('pdf', 'epub') if args.formato == 'ambos' else (args.formato,)
            for destino in exportar(args.arquivo, formatos):
                print(f'Resumo exportado: {destino}')
            return 0
        pasta = Path(args.pasta)
        if not pasta.is_absolute() and len(pasta.parts) == 1:
            raiz = Path(__file__).resolve().parent.parent
            interna = raiz / 'intermediarios' / pasta
            if args.comando in ('criar', 'preparar') or not pasta.exists():
                pasta = interna
        if args.comando == 'visuais':
            gerar_visuais(pasta, args.sobrescrever)
            return 0
        if args.comando in ('criar', 'preparar'):
            preparar(args.texto, pasta)
        if args.comando in ('criar', 'narrar'):
            narrar_cenas(pasta, args.voz)
        if args.comando in ('criar', 'renderizar'):
            nome = args.nome or Path(args.pasta).name
            if not nome or Path(nome).name != nome or nome in ('.', '..'):
                raise ValueError('O nome do vídeo deve ser um nome de arquivo simples.')
            saida = Path(__file__).resolve().parent.parent / 'output' / f'{nome}.mp4'
            print(f'Vídeo criado: {renderizar(pasta, saida, args.gpu, args.dispositivo)}')
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as erro:
        print(f'Erro: {erro}', file=sys.stderr)
        return 1
    return 0


def adicionar_renderizacao(comando):
    comando.add_argument('--gpu', choices=('intel', 'nvidia', 'cpu'), default='intel')
    comando.add_argument('--dispositivo', help='Dispositivo Intel VA-API, por exemplo /dev/dri/renderD128')
    comando.add_argument('--nome', help='Nome do vídeo, sem extensão; padrão: nome da pasta')


if __name__ == '__main__':
    sys.exit(main())
