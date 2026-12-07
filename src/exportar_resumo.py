"""Exporta um resumo Markdown legível para EPUB e PDF, sem reescrever o conteúdo."""
from html import escape
from html.parser import HTMLParser
from pathlib import Path


class BlocosPDF(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocos = []
        self.atual = []
        self.tipo = None

    def handle_starttag(self, tag, attrs):
        if tag in ('h1', 'h2', 'h3', 'p', 'li', 'blockquote'):
            self._fechar()
            self.tipo = tag
        elif tag == 'br':
            self.atual.append('<br/>')
        elif tag == 'strong':
            self.atual.append('<b>')
        elif tag == 'em':
            self.atual.append('<i>')
        elif tag == 'code':
            self.atual.append('<font name="Courier">')
        elif tag == 'a':
            href = dict(attrs).get('href', '')
            if href.startswith(('https://', 'http://')):
                self.atual.append(f'<link href="{escape(href, quote=True)}" color="#2458a6">')

    def handle_endtag(self, tag):
        fechamentos = {'strong': '</b>', 'em': '</i>', 'code': '</font>', 'a': '</link>'}
        if tag in fechamentos:
            self.atual.append(fechamentos[tag])
        elif tag in ('h1', 'h2', 'h3', 'p', 'li', 'blockquote'):
            self._fechar()
        elif tag == 'ul':
            self._fechar()

    def handle_data(self, data):
        if data:
            self.atual.append(escape(data))

    def _fechar(self):
        texto = ''.join(self.atual).strip()
        if texto:
            self.blocos.append((self.tipo or 'p', texto))
        self.atual = []
        self.tipo = None


def exportar(markdown_path, formatos=('pdf', 'epub')):
    try:
        import markdown
        from ebooklib import epub
        from reportlab.lib import colors
        from reportlab.lib.enums import TA_LEFT
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
        from reportlab.platypus import Paragraph, SimpleDocTemplate
    except ImportError as erro:
        raise ValueError('Instale as dependências de exportação: pip install -r requirements.txt') from erro

    origem = Path(markdown_path)
    if not origem.is_file() or origem.suffix.lower() != '.md':
        raise ValueError('Informe um arquivo Markdown (.md) existente.')
    texto = origem.read_text(encoding='utf-8')
    if not texto.strip():
        raise ValueError('O resumo está vazio.')
    desconhecidos = set(formatos) - {'pdf', 'epub'}
    if desconhecidos:
        raise ValueError(f'Formato não suportado: {", ".join(sorted(desconhecidos))}')
    destinos = [origem.with_suffix(f'.{formato}') for formato in formatos]
    existentes = [str(destino) for destino in destinos if destino.exists()]
    if existentes:
        raise FileExistsError('Os arquivos de saída já existem: ' + ', '.join(existentes))
    html = markdown.markdown(texto, extensions=['tables', 'fenced_code', 'sane_lists'])
    resultados = []

    if 'epub' in formatos:
        destino = origem.with_suffix('.epub')
        livro = epub.EpubBook()
        livro.set_identifier(f'chalkflow-{origem.stem}')
        titulo = next((linha[2:].strip() for linha in texto.splitlines() if linha.startswith('# ')), origem.stem.replace('_', ' ').title())
        livro.set_title(titulo)
        livro.set_language('pt-BR')
        capitulo = epub.EpubHtml(title='Resumo de estudo', file_name='resumo.xhtml', lang='pt-BR')
        capitulo.content = f'''<html><head><meta charset="utf-8"/><style>body{{font-family:serif;line-height:1.55;margin:5%;color:#202a35}}h1,h2,h3{{font-family:sans-serif;color:#234b70}}a{{color:#2458a6}}li{{margin:.4em 0}}</style></head><body>{html}</body></html>'''
        livro.add_item(capitulo)
        livro.toc = (capitulo,)
        livro.add_item(epub.EpubNcx())
        livro.add_item(epub.EpubNav())
        livro.spine = ['nav', capitulo]
        epub.write_epub(str(destino), livro)
        resultados.append(destino)

    if 'pdf' in formatos:
        destino = origem.with_suffix('.pdf')
        parser = BlocosPDF()
        parser.feed(html)
        parser._fechar()
        estilos = getSampleStyleSheet()
        estilos.add(ParagraphStyle(name='ResumoTitle', parent=estilos['Title'], fontName='Helvetica-Bold', fontSize=22, leading=27, textColor=colors.HexColor('#234b70'), alignment=TA_LEFT, spaceAfter=18))
        estilos.add(ParagraphStyle(name='ResumoH2', parent=estilos['Heading2'], fontSize=15, leading=19, textColor=colors.HexColor('#234b70'), spaceBefore=14, spaceAfter=7))
        estilos.add(ParagraphStyle(name='ResumoH3', parent=estilos['Heading3'], fontSize=12, leading=16, spaceBefore=10, spaceAfter=5))
        estilos.add(ParagraphStyle(name='ResumoBody', parent=estilos['BodyText'], fontSize=10.5, leading=15, spaceAfter=8))
        estilos.add(ParagraphStyle(name='ResumoList', parent=estilos['BodyText'], fontSize=10.5, leading=15, leftIndent=16, firstLineIndent=-10, bulletIndent=0, spaceAfter=5))
        estilos.add(ParagraphStyle(name='ResumoQuote', parent=estilos['BodyText'], fontSize=10.5, leading=15, leftIndent=18, textColor=colors.HexColor('#536576'), spaceAfter=9))
        historia = []
        for tipo, conteudo in parser.blocos:
            if tipo == 'h1':
                estilo = estilos['ResumoTitle']
            elif tipo == 'h2':
                estilo = estilos['ResumoH2']
            elif tipo == 'h3':
                estilo = estilos['ResumoH3']
            elif tipo == 'li':
                estilo = estilos['ResumoList']
                conteudo = '•  ' + conteudo
            elif tipo == 'blockquote':
                estilo = estilos['ResumoQuote']
            else:
                estilo = estilos['ResumoBody']
            historia.append(Paragraph(conteudo, estilo))
        SimpleDocTemplate(str(destino), pagesize=A4, title=titulo, author='Chalkflow', rightMargin=54, leftMargin=54, topMargin=54, bottomMargin=54).build(historia)
        resultados.append(destino)

    return resultados
