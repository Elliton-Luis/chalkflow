"""Fundos SVG leves para cenas de videoaula, sem imagens externas."""

PALETAS = {
    'folha': ('#f3f1e9', '#958877', '#ffffff'),
    'cartao': ('#f1f3f2', '#849294', '#ffffff'),
    'papel': ('#f3eee7', '#a69683', '#fffcf7'),
}


def fundo_papel(estilo='folha'):
    """Retorna elementos SVG para o fundo de 1280×720 e uma folha de leitura."""
    if estilo not in PALETAS:
        raise ValueError(f'Textura desconhecida: {estilo}')
    fundo, fibra, folha = PALETAS[estilo]
    return f'''<defs>
<pattern id="fibra_papel" patternUnits="userSpaceOnUse" width="160" height="160">
  <path d="M7 17l5 -1 M44 5l3 1 M91 28l8 -1 M136 10l4 1 M18 64l7 -1 M72 73l4 1 M119 57l6 -1 M149 92l5 1 M8 121l6 1 M48 144l4 -1 M93 108l8 1 M125 141l5 -1" fill="none" stroke="{fibra}" stroke-width="1" stroke-linecap="round"/>
  <circle cx="29" cy="36" r="0.8" fill="{fibra}"/><circle cx="83" cy="135" r="0.8" fill="{fibra}"/><circle cx="143" cy="41" r="0.8" fill="{fibra}"/>
</pattern>
</defs>
<rect width="1280" height="720" fill="{fundo}"/>
<rect width="1280" height="720" fill="url(#fibra_papel)" opacity="0.17"/>
<rect x="70" y="132" width="1140" height="457" rx="18" fill="#2b3440" opacity="0.035"/>
<rect x="68" y="128" width="1140" height="457" rx="18" fill="{folha}" stroke="#dfe4e5" stroke-width="1"/>
<rect x="68" y="128" width="1140" height="457" rx="18" fill="url(#fibra_papel)" opacity="0.06"/>'''
