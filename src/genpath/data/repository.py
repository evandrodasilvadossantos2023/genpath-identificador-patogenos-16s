# GenPath - Desenvolvido por Evandro Santos
from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path

from Bio import SeqIO

from genpath.utils.parser import SequenceParsingError, validar_sequencia_dna


class RepositoryError(Exception):
    """Erro de acesso a dados de referência."""


@dataclass(frozen=True)
class ReferenceSequence:
    """Entidade de sequência de referência de patógeno."""

    record_id: str
    genus: str
    species: str
    sequence: str


class SequenceRepository(ABC):
    """Contrato para repositórios de sequências de referência."""

    @abstractmethod
    def get_references(self) -> list[ReferenceSequence]:
        """Retorna lista de sequências de referência disponíveis."""


class LocalFastaRepository(SequenceRepository):
    """Repositório local baseado em arquivo FASTA."""

    def __init__(self, fasta_path: str) -> None:
        self.fasta_path = Path(fasta_path)

    def get_references(self) -> list[ReferenceSequence]:
        """Lê sequências de referência no formato FASTA local."""
        if not self.fasta_path.exists():
            raise RepositoryError(f"Arquivo de referência não encontrado: {self.fasta_path}")

        referencias: list[ReferenceSequence] = []
        try:
            for registro in SeqIO.parse(str(self.fasta_path), "fasta"):
                genero, especie = _extrair_taxonomia(registro.description)
                sequencia = validar_sequencia_dna(str(registro.seq))
                referencias.append(
                    ReferenceSequence(
                        record_id=registro.id,
                        genus=genero,
                        species=especie,
                        sequence=sequencia,
                    )
                )
        except SequenceParsingError as erro:
            raise RepositoryError("Sequência inválida no banco de referência.") from erro
        except Exception as erro:
            raise RepositoryError("Falha na leitura do banco de referência.") from erro

        if not referencias:
            raise RepositoryError("Banco de referência vazio.")
        return referencias


def _extrair_taxonomia(cabecalho: str) -> tuple[str, str]:
    """Extrai gênero e espécie de um cabeçalho FASTA."""
    partes = cabecalho.split()
    if len(partes) < 3:
        return "GeneroNaoInformado", "especie_nao_informada"
    return partes[1], partes[2]
