import os
import subprocess
import sys
from pathlib import Path

NVIDIA_TTS_URL = 'https://877104f7-e885-42b9-8de8-f6e4c6303969.invocation.api.nvcf.nvidia.com/v1/audio/synthesize'
RAIZ = Path(__file__).resolve().parent.parent


def _carregar_env():
    env_path = RAIZ / '.env'
    if not env_path.is_file():
        return
    for linha in env_path.read_text(encoding='utf-8').splitlines():
        linha = linha.strip()
        if not linha or linha.startswith('#') or '=' not in linha:
            continue
        chave, valor = linha.split('=', 1)
        chave = chave.strip()
        if chave.startswith('export '):
            chave = chave[7:].strip()
        valor = valor.strip().strip('"').strip("'")
        if chave:
            os.environ.setdefault(chave, valor)


def _voz_nvidia(voz):
    if voz.startswith('Magpie-'):
        return voz
    if 'Francisca' in voz or 'Thalita' in voz or 'Isabela' in voz or 'Louise' in voz:
        return os.environ.get('NVIDIA_VOICE_FEMALE', 'Magpie-Multilingual.PT-BR.Isabela').strip()
    return os.environ.get('NVIDIA_VOICE_MALE', 'Magpie-Multilingual.PT-BR.Diego').strip()


def _pitch_padrao(voz):
    if 'Francisca' in voz or 'Thalita' in voz:
        return '-6Hz'
    return '-4Hz'


def _fator_ritmo(ritmo):
    valor = ritmo.strip().rstrip('%')
    return max(0.5, min(2.0, 1.0 + float(valor) / 100.0))


def _narrar_nvidia(texto, destino, voz, ritmo, api_key):
    destino = Path(destino)
    wav = destino.with_suffix('.nvidia.tmp.wav')
    url = os.environ.get('NVIDIA_TTS_URL', NVIDIA_TTS_URL).strip()
    try:
        subprocess.run([
            'curl', '-fsS', '--max-time', '30', '-X', 'POST', url,
            '-H', f'Authorization: Bearer {api_key}',
            '-F', f'text={texto}',
            '-F', 'language=pt-BR',
            '-F', f'voice={_voz_nvidia(voz)}',
            '-F', 'encoding=LINEAR_PCM',
            '-F', 'sample_rate_hz=44100',
            '--output', str(wav),
        ], check=True)
        if not wav.is_file() or wav.stat().st_size < 1000:
            raise ValueError('Resposta de áudio vazia do NVIDIA NIM.')
        fator = _fator_ritmo(ritmo)
        subprocess.run([
            'ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
            '-i', str(wav), '-filter:a',
            f'atempo={fator:.2f},equalizer=f=160:t=q:w=1.2:g=2.5',
            '-c:a', 'libmp3lame', '-q:a', '2', str(destino),
        ], check=True)
    finally:
        wav.unlink(missing_ok=True)


def narrar(texto, destino, voz='pt-BR-AntonioNeural', ritmo='+8%', tom=None):
    """Prefere Magpie quando há chave; permite selecionar explicitamente o edge-tts."""
    _carregar_env()
    api_key = os.environ.get('NVIDIA_API_KEY', '').strip()
    provedor = os.environ.get('TTS_PROVEDOR', 'auto').strip().lower()
    if provedor not in ('auto', 'nvidia', 'edge'):
        raise ValueError('TTS_PROVEDOR deve ser auto, nvidia ou edge.')
    if provedor == 'nvidia' and not api_key:
        raise ValueError('TTS_PROVEDOR=nvidia exige NVIDIA_API_KEY.')
    if provedor == 'auto':
        provedor = 'nvidia' if api_key else 'edge'
    if provedor == 'nvidia' and api_key:
        try:
            _narrar_nvidia(texto, destino, voz, ritmo, api_key)
            return
        except (OSError, ValueError, subprocess.CalledProcessError) as erro:
            Path(destino).unlink(missing_ok=True)
            print(f'Aviso: NVIDIA NIM falhou ({type(erro).__name__}); usando edge-tts como fallback.', file=sys.stderr)
    pitch = tom if tom is not None else _pitch_padrao(voz)
    resultado = subprocess.run([
        sys.executable, '-m', 'edge_tts', '--voice', voz,
        f'--rate={ritmo}', f'--pitch={pitch}',
        '--text', texto, '--write-media', str(destino),
    ], capture_output=True, text=True)
    if resultado.returncode != 0:
        # Só o fim do erro: a barra de progresso do edge-tts não deve poluir o log.
        print(resultado.stderr[-400:], file=sys.stderr)
        raise subprocess.CalledProcessError(resultado.returncode, 'edge_tts')
