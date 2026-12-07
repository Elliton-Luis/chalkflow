import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

import pymupdf

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from exportar_resumo import exportar


class ExportarResumoTest(unittest.TestCase):
    def test_exporta_pdf_e_epub_preservando_conteudo(self):
        with tempfile.TemporaryDirectory() as temporario:
            resumo = Path(temporario) / 'resumo_estudo.md'
            resumo.write_text(
                '# Resumo: Aprendizagem\n\n'
                '## Conceitos essenciais\n\n'
                '- **Prática:** recordar ajuda a aprender.\n\n'
                '## Fontes e limites\n\n'
                '- [Fonte](https://example.com).\n',
                encoding='utf-8',
            )
            epub, pdf = exportar(resumo)
            documento = pymupdf.open(pdf)
            texto_pdf = '\n'.join(pagina.get_text() for pagina in documento)
            documento.close()
            self.assertIn('Resumo: Aprendizagem', texto_pdf)
            self.assertIn('Prática:', texto_pdf)
            with zipfile.ZipFile(epub) as arquivo:
                paginas = [arquivo.read(nome).decode('utf-8') for nome in arquivo.namelist() if nome.endswith('.xhtml') and 'resumo' in nome]
            self.assertTrue(paginas)
            self.assertIn('Resumo: Aprendizagem', ''.join(paginas))
            self.assertIn('recordar ajuda a aprender', ''.join(paginas))
            with self.assertRaises(FileExistsError):
                exportar(resumo)


if __name__ == '__main__':
    unittest.main()
