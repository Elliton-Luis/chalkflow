"""Registro persistente das extrações, indexado pelo conteúdo e configuração."""
import hashlib
import json
import sqlite3
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

VERSAO_EXTRACAO = 1
CAMINHO_PADRAO = Path(__file__).resolve().parent.parent / '.dados' / 'extracoes.sqlite3'


def hash_arquivo(arquivo):
    resumo = hashlib.sha256()
    with Path(arquivo).open('rb') as entrada:
        for bloco in iter(lambda: entrada.read(1024 * 1024), b''):
            resumo.update(bloco)
    return resumo.hexdigest()


def versao_pacote(nome):
    try:
        return version(nome)
    except PackageNotFoundError:
        return None


def chave_opcoes(formato, modo, dpi):
    if formato in ('.txt', '.md'):
        formato = 'texto'
    opcoes = {'versao': VERSAO_EXTRACAO, 'formato': formato}
    if formato == '.pdf':
        opcoes.update(ocr=modo, dpi=dpi, idiomas=['pt', 'en'], pymupdf=versao_pacote('pymupdf'), easyocr=versao_pacote('easyocr'))
    elif formato == '.docx':
        opcoes['python_docx'] = versao_pacote('python-docx')
    return json.dumps(opcoes, sort_keys=True, ensure_ascii=False)


class CacheExtracao:
    def __init__(self, caminho=CAMINHO_PADRAO):
        caminho = Path(caminho)
        caminho.parent.mkdir(parents=True, exist_ok=True)
        self.banco = sqlite3.connect(caminho, timeout=3600)
        self.banco.execute('CREATE TABLE IF NOT EXISTS extracoes (hash TEXT NOT NULL, opcoes TEXT NOT NULL, paginas TEXT NOT NULL, PRIMARY KEY (hash, opcoes))')
        self.banco.commit()

    def obter(self, arquivo, extrator, modo, dpi):
        resumo = hash_arquivo(arquivo)
        opcoes = chave_opcoes(Path(arquivo).suffix.lower(), modo, dpi)
        # Uma transação de escrita impede que dois processos executem o mesmo OCR.
        self.banco.execute('BEGIN IMMEDIATE')
        try:
            registro = self.banco.execute('SELECT paginas FROM extracoes WHERE hash = ? AND opcoes = ?', (resumo, opcoes)).fetchone()
            if registro:
                paginas = json.loads(registro[0])
                print(f'Extração reutilizada (SHA-256 {resumo[:12]}).', flush=True)
            else:
                paginas = extrator.extrair(arquivo, modo, dpi)
                if hash_arquivo(arquivo) != resumo:
                    raise ValueError(f'O arquivo mudou durante a extração: {arquivo}')
                self.banco.execute('INSERT INTO extracoes VALUES (?, ?, ?)', (resumo, opcoes, json.dumps(paginas, ensure_ascii=False)))
            self.banco.commit()
            return resumo, paginas
        except BaseException:
            self.banco.rollback()
            raise

    def close(self):
        self.banco.close()
