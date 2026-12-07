import os
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import narracao


class SelecaoNarracaoTest(unittest.TestCase):
    @patch.object(narracao, '_carregar_env')
    @patch.object(narracao, '_narrar_nvidia')
    @patch.object(narracao.subprocess, 'run')
    def test_magpie_automatico_quando_ha_chave(self, executar, nvidia, carregar):
        with patch.dict(os.environ, {'NVIDIA_API_KEY': 'teste'}, clear=True):
            narracao.narrar('Olá', 'saida.mp3')
        nvidia.assert_called_once_with('Olá', 'saida.mp3', 'pt-BR-AntonioNeural', '+8%', 'teste')
        executar.assert_not_called()

    @patch.object(narracao, '_carregar_env')
    @patch.object(narracao, '_narrar_nvidia')
    @patch.object(narracao.subprocess, 'run')
    def test_edge_pode_ser_escolhido(self, executar, nvidia, carregar):
        executar.return_value = SimpleNamespace(returncode=0, stderr='')
        with patch.dict(os.environ, {'NVIDIA_API_KEY': 'teste', 'TTS_PROVEDOR': 'edge'}, clear=True):
            narracao.narrar('Olá', 'saida.mp3')
        nvidia.assert_not_called()
        executar.assert_called_once()

    @patch.object(narracao, '_carregar_env')
    def test_nvidia_exige_chave(self, carregar):
        with patch.dict(os.environ, {'TTS_PROVEDOR': 'nvidia'}, clear=True):
            with self.assertRaisesRegex(ValueError, 'NVIDIA_API_KEY'):
                narracao.narrar('Olá', 'saida.mp3')


if __name__ == '__main__':
    unittest.main()
