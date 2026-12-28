# GenPath - Desenvolvido por Evandro Santos
from dataclasses import dataclass

from genpath.core.alignment import AlignmentResult, GlobalAligner
from genpath.data.repository import ReferenceSequence, SequenceRepository
from genpath.utils.parser import SequenceParsingError


@dataclass(frozen=True)
class DiagnosticResult:
    """Resultado consolidado do diagnóstico molecular."""

    genus: str
    species: str
    classification: str
    identity_percent: float
    coverage_percent: float
    e_value: float
    score: float
    matched_record_id: str
    aligned_sample: str
    aligned_reference: str
    match_line: str


# Abaixo disso o trecho é curto ou parcial demais para sustentar uma identificação.
MIN_SEQUENCE_LENGTH = 100
MIN_COVERAGE_PERCENT = 80.0


class DiagnosisService:
    """Orquestra comparação de sequência e classificação taxonômica."""

    def __init__(self, repository: SequenceRepository, aligner: GlobalAligner) -> None:
        self.repository = repository
        self.aligner = aligner

    def diagnosticar(self, sequencia_paciente: str) -> DiagnosticResult:
        """Compara sequência do paciente com banco e retorna melhor correspondência."""
        if len(sequencia_paciente) < MIN_SEQUENCE_LENGTH:
            raise SequenceParsingError(
                f"Sequência curta demais: {len(sequencia_paciente)} bases "
                f"(mínimo: {MIN_SEQUENCE_LENGTH})."
            )

        comparacoes: list[tuple[ReferenceSequence, AlignmentResult]] = [
            (referencia, self.aligner.align(sequencia_paciente, referencia.sequence))
            for referencia in self.repository.get_references()
        ]

        # Primeiro quem tem cobertura suficiente; depois identidade; o score desempata.
        def ordem(item: tuple[ReferenceSequence, AlignmentResult]) -> tuple[bool, float, float]:
            alinhamento = item[1]
            return (
                alinhamento.coverage_percent >= MIN_COVERAGE_PERCENT,
                alinhamento.identity_percent,
                alinhamento.score,
            )

        melhor_ref, melhor_alinhamento = max(comparacoes, key=ordem)
        empatadas = {
            (referencia.genus, referencia.species)
            for referencia, alinhamento in comparacoes
            if ordem((referencia, alinhamento)) == ordem((melhor_ref, melhor_alinhamento))
        }

        if melhor_alinhamento.coverage_percent < MIN_COVERAGE_PERCENT:
            classificacao = "Inconclusivo (cobertura insuficiente)"
        elif len(empatadas) > 1:
            classificacao = "Inconclusivo (empate entre espécies)"
        else:
            classificacao = _classificar_identidade(melhor_alinhamento.identity_percent)

        return DiagnosticResult(
            genus=melhor_ref.genus,
            species=melhor_ref.species,
            classification=classificacao,
            identity_percent=melhor_alinhamento.identity_percent,
            coverage_percent=melhor_alinhamento.coverage_percent,
            e_value=melhor_alinhamento.e_value,
            score=melhor_alinhamento.score,
            matched_record_id=melhor_ref.record_id,
            aligned_sample=melhor_alinhamento.aligned_sample,
            aligned_reference=melhor_alinhamento.aligned_reference,
            match_line=melhor_alinhamento.match_line,
        )


def _classificar_identidade(identidade: float) -> str:
    """Aplica regra de negócio para classificação taxonômica."""
    if identidade >= 99.0:
        return "Espécie confirmada"
    if identidade >= 97.0:
        return "Espécie provável"
    if identidade >= 95.0:
        return "Gênero provável"
    return "Gênero inconclusivo"
