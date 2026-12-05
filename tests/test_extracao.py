import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import pymupdf
from docx import Document

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from extracao import Extrator, salvar


class ExtracaoConjuntaTest(unittest.TestCase):
    def test_reune_quatro_formatos_preservando_fontes_e_ordem_docx(self):
        with tempfile.TemporaryDirectory() as temporario:
            raiz = Path(temporario)
            entrada = raiz / 'entrada'
            entrada.mkdir()
            (entrada / 'notas.txt').write_text('Nota em texto', encoding='utf-8')
            (entrada / 'resumo.md').write_text('# Resumo', encoding='utf-8')
            doc = Document()
            doc.add_paragraph('Antes da tabela')
            tabela = doc.add_table(rows=1, cols=2)
            tabela.cell(0, 0).text = 'Primeira célula'
            tabela.cell(0, 1).text = 'Segunda célula'
            doc.add_paragraph('Depois da tabela')
            doc.save(entrada / 'documento.docx')
            pdf = pymupdf.open()
            pdf.new_page().insert_text((40, 80), 'Conteudo digital suficientemente longo para ser extraido diretamente do documento.')
            pdf.save(entrada / 'material.pdf')
            pdf.close()
            saida = raiz / 'resultado.txt'
            salvar(entrada, saida, cache_caminho=raiz / 'cache.sqlite3')
            texto = saida.read_text(encoding='utf-8')
            for nome in ('notas.txt', 'resumo.md', 'documento.docx', 'material.pdf'):
                self.assertIn(f'Fonte: {nome}', texto)
            self.assertLess(texto.index('Antes da tabela'), texto.index('Primeira célula | Segunda célula'))
            self.assertLess(texto.index('Segunda célula'), texto.index('Depois da tabela'))
            self.assertIn('--- Página 1 ---', texto)
            self.assertIn('sem paginação', texto)
            with self.assertRaises(FileExistsError):
                salvar(entrada, saida)

    def test_nao_grava_extracao_parcial_com_formato_desconhecido(self):
        with tempfile.TemporaryDirectory() as temporario:
            raiz = Path(temporario)
            entrada = raiz / 'entrada'
            entrada.mkdir()
            (entrada / 'arquivo.txt').write_text('texto')
            (entrada / 'arquivo.xyz').write_text('outro')
            saida = raiz / 'resultado.txt'
            with self.assertRaisesRegex(ValueError, 'arquivo.xyz'):
                salvar(entrada, saida)
            self.assertFalse(saida.exists())

    def test_cache_persistente_deduplica_e_reprocessa_alteracoes(self):
        with tempfile.TemporaryDirectory() as temporario:
            raiz = Path(temporario)
            entrada = raiz / 'entrada'
            entrada.mkdir()
            primeiro = entrada / 'primeiro.txt'
            primeiro.write_text('Conteúdo idêntico', encoding='utf-8')
            (entrada / 'segundo.md').write_text('Conteúdo idêntico', encoding='utf-8')
            cache = raiz / 'cache.sqlite3'
            original = Extrator.extrair
            with patch.object(Extrator, 'extrair', autospec=True, side_effect=original) as extrair:
                salvar(entrada, raiz / 'saida1.txt', cache_caminho=cache)
                self.assertEqual(extrair.call_count, 1)
                texto = (raiz / 'saida1.txt').read_text(encoding='utf-8')
                self.assertEqual(texto.splitlines().count('Conteúdo idêntico'), 1)
                self.assertIn('Fonte: segundo.md', texto)
                salvar(entrada, raiz / 'saida2.txt', cache_caminho=cache)
                self.assertEqual(extrair.call_count, 1)
                primeiro.write_text('Conteúdo alterado', encoding='utf-8')
                salvar(entrada, raiz / 'saida3.txt', cache_caminho=cache)
                self.assertEqual(extrair.call_count, 2)

    def test_configuracao_de_pdf_invalida_cache(self):
        with tempfile.TemporaryDirectory() as temporario:
            raiz = Path(temporario)
            pdf = raiz / 'material.pdf'
            documento = pymupdf.open()
            documento.new_page().insert_text((40, 80), 'Conteudo suficientemente longo para extracao nativa sem OCR.')
            documento.save(pdf)
            documento.close()
            cache = raiz / 'cache.sqlite3'
            original = Extrator.extrair
            with patch.object(Extrator, 'extrair', autospec=True, side_effect=original) as extrair:
                salvar(pdf, raiz / 'saida1.txt', dpi=250, cache_caminho=cache)
                salvar(pdf, raiz / 'saida2.txt', dpi=250, cache_caminho=cache)
                self.assertEqual(extrair.call_count, 1)
                salvar(pdf, raiz / 'saida3.txt', dpi=300, cache_caminho=cache)
                self.assertEqual(extrair.call_count, 2)


if __name__ == '__main__':
    unittest.main()
