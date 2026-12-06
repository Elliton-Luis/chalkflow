import subprocess
import sys


def narrar(texto, destino, voz='pt-BR-AntonioNeural', ritmo='+4%'):
    """Adaptador TTS; edge-tts envia o texto ao serviço online da Microsoft."""
    subprocess.run([
        sys.executable, '-m', 'edge_tts', '--voice', voz, f'--rate={ritmo}',
        '--text', texto, '--write-media', str(destino),
    ], check=True)
