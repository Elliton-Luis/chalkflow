"""Configuração de codificação NVIDIA NVENC."""


def configuracao(dispositivo=None):
    if dispositivo is not None:
        raise ValueError('--dispositivo é destinado à GPU Intel; NVIDIA usa o dispositivo padrão do NVENC.')
    return ([], 'format=yuv420p', ['-c:v', 'h264_nvenc', '-preset', 'p4', '-cq', '22'])
