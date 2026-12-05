"""Extração local de texto nativo e OCR de documentos e imagens."""
import re
import unicodedata
from pathlib import Path

from cache_extracao import CacheExtracao, CAMINHO_PADRAO

FORMATOS = {'.pdf', '.txt', '.md', '.docx'}


def normalizar(texto):
    texto = unicodedata.normalize('NFKD', texto.casefold())
    return ' '.join(re.findall(r'\w+', ''.join(c for c in texto if not unicodedata.combining(c))))


class Extrator:
    def __init__(self, idiomas=('pt', 'en')):
        self.idiomas = idiomas
        self.leitor = None

    def ocr(self, imagem):
        if self.leitor is None:
            try:
                import easyocr
            except ImportError as erro:
                raise ValueError('Instale as dependências do OCR: pip install -r requirements.txt') from erro
            print('Inicializando OCR (na primeira execução, os modelos são baixados)...', flush=True)
            self.leitor = easyocr.Reader(list(self.idiomas), gpu=False, verbose=False)
        return self.leitor.readtext(imagem, detail=0, paragraph=False)

    def extrair(self, arquivo, modo='auto', dpi=250):
        arquivo = Path(arquivo)
        if arquivo.suffix.lower() not in FORMATOS:
            raise ValueError(f'Formato não suportado: {arquivo}')
        if arquivo.suffix.lower() in ('.txt', '.md'):
            return [(arquivo.read_text(encoding='utf-8').strip(), [], False)]
        if arquivo.suffix.lower() == '.docx':
            try:
                from docx import Document
                from docx.table import Table
            except ImportError as erro:
                raise ValueError('Instale as dependências: pip install -r requirements.txt') from erro
            documento = Document(arquivo)
            blocos = []
            for bloco in documento.iter_inner_content():
                if isinstance(bloco, Table):
                    blocos.extend(' | '.join(celula.text.replace('\n', ' / ') for celula in linha.cells) for linha in bloco.rows)
                elif bloco.text.strip():
                    blocos.append(bloco.text)
            return [('\n'.join(blocos), [], False)]
        try:
            import pymupdf
        except ImportError as erro:
            raise ValueError('Instale as dependências: pip install -r requirements.txt') from erro
        if dpi < 100 or dpi > 400:
            raise ValueError('O DPI deve estar entre 100 e 400.')
        resultados = []
        if arquivo.suffix.lower() == '.pdf':
            with pymupdf.open(arquivo) as documento:
                if documento.needs_pass:
                    raise ValueError('O PDF está protegido por senha.')
                for pagina in documento:
                    nativo = pagina.get_text('text', sort=True).strip()
                    # Páginas mistas podem conter texto relevante em imagens.
                    imagens = pagina.get_image_info()
                    area = pagina.rect.get_area()
                    imagem_significativa = any(pymupdf.Rect(i['bbox']).get_area() > area * 0.05 for i in imagens)
                    usar_ocr = modo == 'sempre' or len(normalizar(nativo)) < 40 or imagem_significativa
                    linhas = []
                    if usar_ocr:
                        import numpy as np
                        pix = pagina.get_pixmap(dpi=dpi, colorspace=pymupdf.csRGB, alpha=False)
                        imagem = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3).copy()
                        linhas = self.ocr(imagem)
                    resultados.append((nativo, linhas, usar_ocr))
                    print(f'Página {pagina.number + 1}/{len(documento)}: ' + ('texto + OCR' if nativo and usar_ocr else 'OCR' if usar_ocr else 'texto nativo'), flush=True)
        return resultados


def salvar(arquivo, destino, modo='auto', dpi=250, cache_caminho=CAMINHO_PADRAO):
    arquivo, destino = Path(arquivo), Path(destino)
    if destino.exists():
        raise FileExistsError(f'O arquivo já existe: {destino}')
    if arquivo.is_dir():
        arquivos = sorted((p for p in arquivo.rglob('*') if p.is_file() and p.name != '.gitkeep'), key=lambda p: str(p.relative_to(arquivo)).casefold())
        if not arquivos:
            raise ValueError(f'A pasta está vazia: {arquivo}')
        nao_suportados = [str(p.relative_to(arquivo)) for p in arquivos if p.suffix.lower() not in FORMATOS]
        if nao_suportados:
            raise ValueError('Formatos não suportados: ' + ', '.join(nao_suportados))
    elif arquivo.is_file():
        arquivos = [arquivo]
    else:
        raise FileNotFoundError(f'Arquivo não encontrado: {arquivo}')
    if not 100 <= dpi <= 400:
        raise ValueError('O DPI deve estar entre 100 e 400.')
    extrator = Extrator()
    partes = []
    vistos = {}
    cache = CacheExtracao(cache_caminho)
    try:
        for fonte in arquivos:
            nome = str(fonte.relative_to(arquivo) if arquivo.is_dir() else fonte.name)
            print(f'Processando: {nome}', flush=True)
            resumo, paginas = cache.obter(fonte, extrator, modo, dpi)
            formato = fonte.suffix.lower()
            chave = (resumo, 'texto' if formato in ('.txt', '.md') else formato)
            if chave in vistos:
                partes.append(f'=== Fonte: {nome} ===\n[Conteúdo idêntico ao de {vistos[chave]}; não repetido.]')
            else:
                vistos[chave] = nome
                partes.append(f'=== Fonte: {nome} ===\n\n' + formatar_paginas(paginas, fonte.suffix.lower() == '.pdf'))
    finally:
        cache.close()
    destino.parent.mkdir(parents=True, exist_ok=True)
    with destino.open('x', encoding='utf-8') as saida:
        saida.write('\n\n'.join(partes) + '\n')
    return destino


def formatar_paginas(paginas, paginado=True):
    partes = []
    for numero, (nativo, linhas, usou_ocr) in enumerate(paginas, 1):
        conteudo = [f'--- Página {numero} ---' if paginado else '--- Conteúdo do documento (sem paginação) ---']
        if nativo:
            conteudo += ['[Texto nativo]', nativo]
        # Preserve o OCR adicional mesmo em páginas mistas; descarte apenas linhas
        # que já aparecem integralmente no texto nativo.
        base = normalizar(nativo)
        novas = [linha for linha in linhas if normalizar(linha) and normalizar(linha) not in base]
        if novas:
            conteudo += ['[OCR]', '\n'.join(novas)]
        elif not nativo:
            conteudo += ['[Nenhum texto reconhecido; conferir página original]']
        partes.append('\n'.join(conteudo))
    return '\n\n'.join(partes)
