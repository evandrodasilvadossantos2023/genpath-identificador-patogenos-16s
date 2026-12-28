# GenPath - Desenvolvido por Evandro Santos
from io import StringIO
from pathlib import Path

from Bio import SeqIO


class SequenceParsingError(Exception):
    """Erro de parsing/validação de sequência de DNA."""


def _normalizar_sequencia(sequencia_bruta: str) -> str:
    """Remove espaços e normaliza para letras maiúsculas."""
    return "".join(sequencia_bruta.split()).upper()


def validar_sequencia_dna(sequencia: str) -> str:
    """Valida se a sequência contém apenas bases A, T, C e G."""
    sequencia_limpa = _normalizar_sequencia(sequencia)
    if not sequencia_limpa:
        raise SequenceParsingError("A sequência está vazia.")

    bases_validas = {"A", "T", "C", "G"}
    bases_invalidas = sorted(set(sequencia_limpa) - bases_validas)
    if bases_invalidas:
        raise SequenceParsingError(
            f"Bases inválidas encontradas: {', '.join(bases_invalidas)}"
        )
    return sequencia_limpa


def detectar_bases_invalidas(sequencia: str) -> list[int]:
    """Retorna índices das bases inválidas em uma sequência normalizada."""
    sequencia_limpa = _normalizar_sequencia(sequencia)
    bases_validas = {"A", "T", "C", "G"}
    return [indice for indice, base in enumerate(sequencia_limpa) if base not in bases_validas]


def extrair_sequencia(conteudo: str) -> str:
    """Extrai a sequência de um texto puro ou FASTA com um único registro (sem validar bases)."""
    conteudo = conteudo.lstrip("\ufeff").strip()
    if conteudo.startswith(">"):
        registros = list(SeqIO.parse(StringIO(conteudo), "fasta"))
        if len(registros) > 1:
            raise SequenceParsingError(
                f"Há {len(registros)} sequências na entrada; envie uma por vez."
            )
        conteudo = str(registros[0].seq)
    return _normalizar_sequencia(conteudo)


def carregar_sequencia_bruta(caminho_arquivo: str) -> str:
    """Lê um arquivo .fasta/.fa/.fna/.txt sem validar as bases (a GUI destaca as inválidas)."""
    arquivo = Path(caminho_arquivo)
    if not arquivo.is_file():
        raise SequenceParsingError(f"Arquivo não encontrado: {arquivo}")
    if arquivo.suffix.lower() not in {".fasta", ".fa", ".fna", ".txt"}:
        raise SequenceParsingError("Formato inválido. Use arquivos .fasta, .fa, .fna ou .txt.")

    try:
        return extrair_sequencia(arquivo.read_text(encoding="utf-8-sig"))
    except UnicodeDecodeError as erro:
        raise SequenceParsingError("Falha ao ler arquivo de texto UTF-8.") from erro


def carregar_sequencia_paciente(caminho_arquivo: str) -> str:
    """Lê e valida a sequência do paciente."""
    return validar_sequencia_dna(carregar_sequencia_bruta(caminho_arquivo))
