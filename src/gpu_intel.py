"""Configuração de codificação Intel via VA-API."""
from pathlib import Path


def configuracao(dispositivo=None):
    if dispositivo is None:
        for render in sorted(Path('/sys/class/drm').glob('renderD*')):
            try:
                if (render / 'device/vendor').read_text().strip() == '0x8086':
                    dispositivo = f'/dev/dri/{render.name}'
                    break
            except OSError:
                continue
    if dispositivo is None:
        raise ValueError('Nenhuma GPU Intel encontrada. Informe --dispositivo com o caminho /dev/dri/renderD*.')
    return (['-vaapi_device', str(dispositivo)],
            'format=nv12,hwupload', ['-c:v', 'h264_vaapi', '-qp', '22'])
