"""Modelos visuais prontos (SVG 1280x720). A IA escreve só os dados; o desenho vem daqui.

Cada função recebe `dados` (dict) e devolve o corpo do SVG. `renderizar_modelo`
monta o arquivo completo com fundo, rodapé e numeração.
"""
from html import escape

CORES = ['#1e3a8a', '#0284c7', '#d97706', '#16a34a', '#7c3aed']


def _t(x, y, texto, tam=22, peso='normal', cor='#0f172a', ancora='start', fonte='sans-serif'):
    return (f'<text x="{x}" y="{y}" text-anchor="{ancora}" font-family="{fonte}" font-size="{tam}" '
            f'font-weight="{peso}" fill="{cor}">{escape(str(texto))}</text>')


def _cabecalho(titulo):
    return ('<rect x="0" y="0" width="1280" height="96" fill="#0f3d7a"/>'
            + _t(64, 60, titulo, 32, 'bold', '#ffffff'))


def _pilula(x, y, largura, texto, fundo, cor):
    return (f'<rect x="{x}" y="{y}" width="{largura}" height="38" rx="19" fill="{fundo}"/>'
            + _t(x + largura / 2, y + 25, texto, 16, 'bold', cor, 'middle'))


def capa(d):
    cor = d.get('cor', '#2563eb')
    return (_t(96, 130, d['tag'], 20, 'bold', cor)
            + f'<rect x="96" y="170" width="6" height="210" rx="3" fill="{cor}"/>'
            + _t(132, 232, d['linha1'], 44, 'bold')
            + _t(132, 294, d['linha2'], 44, 'bold', cor)
            + _t(132, 360, d.get('sub', ''), 24, 'normal', '#475569'))


def contraste(d):
    corpo = _cabecalho(d['titulo'])
    for x, cor_t, cor_b, rot, itens in (
            (64, '#166534', '#16a34a', '✓ ' + d['sim_titulo'], d['sim']),
            (660, '#991b1b', '#dc2626', '✕ ' + d['nao_titulo'], d['nao'])):
        corpo += (f'<rect x="{x}" y="148" width="556" height="476" rx="14" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.5"/>'
                  f'<rect x="{x}" y="148" width="556" height="8" rx="4" fill="{cor_b}"/>'
                  + _t(x + 36, 212, rot, 26, 'bold', cor_t))
        for i, item in enumerate(itens[:4]):
            corpo += _t(x + 36, 292 + i * 78, item, 24, 'bold')
    return corpo


def pergunta(d):
    fundo, cor = d.get('pilula_fundo', '#f3e8ff'), d.get('pilula_cor', '#6b21a8')
    return (_cabecalho(d['titulo'])
            + '<rect x="160" y="190" width="960" height="340" rx="18" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.5"/>'
            + _pilula(200, 228, 240, d['rotulo'], fundo, cor)
            + _t(200, 330, d['linha1'], 34, 'bold')
            + _t(200, 382, d['linha2'], 34, 'bold', cor))


def pausa(d):
    linhas = d['linhas']
    corpo = ('<rect x="120" y="130" width="260" height="42" rx="21" fill="#2563eb"/>'
             + _t(250, 157, d.get('rotulo', 'PAUSA PARA PENSAR (3,5 s)'), 17, 'bold', '#ffffff', 'middle'))
    for i, linha in enumerate(linhas[:3]):
        corpo += _t(120, 278 + i * 58 if i < 2 else 408, linha, 38, 'bold', '#ffffff' if i < 2 else '#93c5fd')
    return corpo


def ponte(d):
    corpo = _cabecalho(d['titulo'])
    estilos = [('#f1f5f9', '#cbd5e1', '#0f172a', '#475569'),
               ('#eff6ff', '#2563eb', '#1e3a8a', '#1e40af'),
               ('#16a34a', '#16a34a', '#ffffff', '#dcfce7')]
    for i, (bloco, (fundo, borda, c1, c2)) in enumerate(zip(d['blocos'], estilos)):
        x = 80 + i * 405
        corpo += (f'<rect x="{x}" y="210" width="310" height="260" rx="16" fill="{fundo}" stroke="{borda}" stroke-width="2.5"/>'
                  + _t(x + 155, 310, bloco['titulo'], 25, 'bold', c1, 'middle')
                  + _t(x + 155, 356, bloco.get('sub', ''), 19, 'normal', c2, 'middle'))
        if i < 2:
            corpo += (f'<line x1="{x + 310}" y1="340" x2="{x + 386}" y2="340" stroke="#2563eb" stroke-width="5"/>'
                      f'<polygon points="{x + 378},328 {x + 378},352 {x + 398},340" fill="#2563eb"/>')
    return corpo


def camadas(d):
    corpo = _cabecalho(d['titulo'])
    for i, texto in enumerate(d['itens'][:5]):
        y = 138 + i * 96
        corpo += (f'<rect x="120" y="{y}" width="1040" height="80" rx="12" fill="{CORES[i % 5]}"/>'
                  + _t(160, y + 48, texto, 23, 'bold', '#ffffff'))
    return corpo


def grade(d):
    corpo = _cabecalho(d['titulo'])
    posicoes = [(64, 148, '#2563eb'), (660, 148, '#16a34a'), (64, 390, '#7c3aed'), (660, 390, '#dc2626')]
    for (x, y, cor), item in zip(posicoes, d['itens']):
        corpo += (f'<rect x="{x}" y="{y}" width="556" height="214" rx="14" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.5"/>'
                  f'<rect x="{x}" y="{y}" width="8" height="214" rx="4" fill="{cor}"/>'
                  + _t(x + 36, y + 84, item['titulo'], 26, 'bold')
                  + _t(x + 36, y + 130, item.get('sub', ''), 20, 'normal', '#475569'))
    return corpo


def numero(d):
    corpo = _cabecalho(d['titulo'])
    cor = d.get('cor', '#dc2626')
    corpo += (_t(120, 390, d['numero'], d.get('tamanho', 128), 'bold', cor)
              + _t(120, 448, d['legenda'], 26, 'bold')
              + '<line x1="600" y1="200" x2="600" y2="520" stroke="#cbd5e1" stroke-width="2"/>'
              + _t(650, 290, d.get('lado_titulo', ''), 26, 'bold', '#1e3a8a'))
    for i, item in enumerate(d.get('lado', [])[:4]):
        corpo += _t(650, 352 + i * 46, item, 22, 'normal', '#334155')
    return corpo


def tabela(d):
    colunas, linhas = d['colunas'], d['linhas']
    n = len(colunas)
    xs = [96 + i * (1088 // n) for i in range(n)]
    corpo = (_cabecalho(d['titulo'])
             + '<rect x="64" y="156" width="1152" height="58" rx="10" fill="#0f3d7a"/>')
    for x, col in zip(xs, colunas):
        corpo += _t(x, 192, col, 20, 'bold', '#ffffff')
    destaque = d.get('destaque')
    for r, linha in enumerate(linhas[:5]):
        y = 284 + r * 80
        if r == destaque:
            corpo += f'<rect x="64" y="{y - 44}" width="1152" height="72" rx="10" fill="#eff6ff"/>'
        for j, (x, celula) in enumerate(zip(xs, linha)):
            corpo += _t(x, y, celula, 22 if j == 0 else 21, 'bold' if j == 0 else 'normal',
                        '#1e3a8a' if j == 0 else '#334155')
        corpo += f'<line x1="64" y1="{y + 28}" x2="1216" y2="{y + 28}" stroke="#e2e8f0" stroke-width="1.5"/>'
    return corpo


def citacao(d):
    corpo = _t(120, 220, '“', 96, 'bold', '#3b82f6')
    for i, linha in enumerate(d['linhas'][:3]):
        corpo += _t(160, 290 + i * 58, linha, 38, 'bold', '#ffffff' if i < len(d['linhas']) - 1 else '#93c5fd')
    return corpo + _t(160, 290 + len(d['linhas'][:3]) * 58 + 20, d.get('fonte', ''), 22, 'normal', '#bfdbfe')


MODELOS = {
    'capa': capa, 'contraste': contraste, 'pergunta': pergunta, 'pausa': pausa, 'ponte': ponte,
    'camadas': camadas, 'grade': grade, 'numero': numero, 'tabela': tabela, 'citacao': citacao,
}
FUNDO_ESCURO = {'pausa', 'citacao'}


def renderizar_modelo(nome, dados, numero_cena, total):
    if nome not in MODELOS:
        raise ValueError(f'Modelo desconhecido: {nome}. Disponíveis: {", ".join(MODELOS)}')
    try:
        corpo = MODELOS[nome](dados)
    except KeyError as erro:
        raise ValueError(f'Modelo "{nome}": falta o campo {erro} em "dados".') from erro
    escuro = nome in FUNDO_ESCURO
    fundo, rodape = ('#0f3d7a', '#93c5fd') if escuro else ('#f8fafc', '#94a3b8')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720">'
            f'<rect width="1280" height="720" fill="{fundo}"/>{corpo}'
            + _t(1216, 684, f'{numero_cena} / {total}', 18, 'normal', rodape, 'end')
            + '</svg>')
