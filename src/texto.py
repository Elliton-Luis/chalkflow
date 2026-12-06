import re
import textwrap
from html import escape


def dividir(texto, limite=220):
    """Divide sem perder palavras, inclusive quando uma frase é muito longa."""
    palavras = texto.split()
    if not palavras:
        raise ValueError('O texto está vazio.')
    cenas, atual = [], ''
    for palavra in palavras:
        proximo = f'{atual} {palavra}'.strip()
        if atual and len(proximo) > limite:
            cenas.append(atual)
            atual = palavra
        else:
            atual = proximo
        if len(atual) >= 80 and re.search(r'[.!?][”"\']?$', atual):
            cenas.append(atual)
            atual = ''
    if atual:
        cenas.append(atual)
    return cenas


def criar_svg(texto, numero, total):
    linhas = textwrap.wrap(texto, width=42, break_long_words=True) or ['']
    if len(linhas) > 10:
        raise ValueError('Cena longa demais para o visual; divida o texto em trechos menores.')
    inicio = 300 - (len(linhas) - 1) * 23
    elementos = ''.join(
        f'<text x="100" y="{inicio + i * 46}" font-size="34" fill="#172554">{escape(linha)}</text>'
        for i, linha in enumerate(linhas)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720">
<defs><pattern id="pontos" width="32" height="32" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#64748b"/></pattern></defs>
<rect width="1280" height="720" fill="#f8fafc"/>
<rect width="1280" height="720" fill="url(#pontos)" opacity="0.12"/>
<rect x="0" y="0" width="18" height="720" fill="#2563eb"/>
<g font-family="sans-serif">{elementos}<text x="100" y="650" font-size="22" fill="#64748b">{numero} / {total}</text></g>
</svg>'''
