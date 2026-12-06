import json
import subprocess
from pathlib import Path

import gpu_intel
import gpu_nvidia


def executar(*comando):
    subprocess.run([str(item) for item in comando], check=True)


def duracao(audio):
    resultado = subprocess.run([
        'ffprobe', '-v', 'error', '-show_entries', 'format=duration',
        '-of', 'json', str(audio),
    ], check=True, capture_output=True, text=True)
    return float(json.loads(resultado.stdout)['format']['duration'])


def renderizar(pasta, saida=None, gpu='intel', dispositivo=None):
    pasta = Path(pasta).resolve()
    roteiro = json.loads((pasta / 'roteiro.json').read_text(encoding='utf-8'))
    saida = Path(saida).resolve() if saida else pasta / 'video.mp4'
    if saida.exists():
        raise FileExistsError(f'O vídeo já existe: {saida}')
    cenas = roteiro['cenas']
    if not cenas:
        raise ValueError('O roteiro não contém cenas.')
    for cena in cenas:
        for chave in ('visual', 'audio'):
            if not (pasta / cena[chave]).is_file():
                raise FileNotFoundError(f'Arquivo ausente: {pasta / cena[chave]}')
    if gpu == 'intel':
        opcoes_entrada, filtro, codec = gpu_intel.configuracao(dispositivo)
    elif gpu == 'nvidia':
        opcoes_entrada, filtro, codec = gpu_nvidia.configuracao(dispositivo)
    elif gpu == 'cpu':
        if dispositivo:
            raise ValueError('--dispositivo só pode ser usado com --gpu intel.')
        opcoes_entrada, filtro, codec = [], 'format=yuv420p', ['-c:v', 'libx264', '-preset', 'veryfast']
    else:
        raise ValueError(f'GPU não suportada: {gpu}')
    saida.parent.mkdir(parents=True, exist_ok=True)
    trabalho = pasta / 'intermediarios_renderizacao'
    trabalho.mkdir(exist_ok=True)
    arquivos = []
    for indice, cena in enumerate(cenas, 1):
        visual, audio = pasta / cena['visual'], pasta / cena['audio']
        png = trabalho / f'quadro_{indice:03}.png'
        segmento = trabalho / f'segmento_{indice:03}.mp4'
        if png.exists() or segmento.exists():
            raise FileExistsError(f'Arquivos intermediários da cena {indice} já existem.')
        if visual.suffix.lower() == '.svg':
            executar('rsvg-convert', '-o', png, visual)
        elif visual.suffix.lower() == '.png':
            png = visual
        else:
            raise ValueError(f'Formato visual não suportado: {visual.suffix}; use SVG ou PNG.')
        segundos = duracao(audio)
        pausa = float(cena.get('pausa', 1.2))
        if pausa < 0:
            raise ValueError(f'Pausa inválida na cena {indice}: {pausa}')
        executar('ffmpeg', '-hide_banner', '-loglevel', 'error', '-n', *opcoes_entrada,
                 '-loop', '1', '-framerate', '25', '-i', png, '-i', audio,
                 '-t', f'{segundos + pausa:.3f}', '-af', f'apad=pad_dur={pausa:.3f}', '-vf',
                 f'scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2:white,{filtro}',
                 *codec, '-c:a', 'aac',
                 '-ar', '44100', '-ac', '2', segmento)
        arquivos.append(segmento)
    lista = trabalho / 'segmentos.txt'
    if lista.exists():
        raise FileExistsError(f'O arquivo já existe: {lista}')
    # Nomes controlados pelo programa; caminhos com espaços e apóstrofos são evitados.
    lista.write_text(''.join(f"file '{arquivo.name}'\n" for arquivo in arquivos), encoding='utf-8')
    executar('ffmpeg', '-hide_banner', '-loglevel', 'error', '-n', '-f', 'concat',
             '-safe', '1', '-i', lista, '-c', 'copy', saida)
    return saida
