# GenPath - Desenvolvido por Evandro Santos
from dataclasses import dataclass
from math import exp

from Bio.Align import PairwiseAligner


@dataclass(frozen=True)
class AlignmentResult:
    """Resultado de um alinhamento global."""

    score: float
    identity_percent: float
    coverage_percent: float
    e_value: float
    aligned_length: int
    aligned_sample: str
    aligned_reference: str
    match_line: str


class GlobalAligner:
    """Alinhamento semiglobal (global sem penalizar gaps nas pontas) e suas métricas."""

    def __init__(
        self,
        match_score: float = 2.0,
        mismatch_score: float = -1.0,
        gap_open: float = -5.0,
        gap_extend: float = -0.5,
    ) -> None:
        self.aligner = PairwiseAligner(mode="global")
        self.aligner.match_score = match_score
        self.aligner.mismatch_score = mismatch_score
        self.aligner.open_gap_score = gap_open
        self.aligner.extend_gap_score = gap_extend
        # Leituras parciais do 16S não podem ser punidas pelas pontas que não cobrem.
        self.aligner.end_gap_score = 0.0

    def align(self, sequence_a: str, sequence_b: str) -> AlignmentResult:
        """Alinha duas sequências de DNA já validadas (não vazias)."""
        # Só o primeiro alinhamento ótimo: len() do conjunto pode estourar (OverflowError).
        alinhamento = self.aligner.align(sequence_a, sequence_b)[0]
        alinhada_a, alinhada_b = alinhamento[0], alinhamento[1]
        identidade, cobertura, comprimento = _calcular_metricas(alinhada_a, alinhada_b)

        return AlignmentResult(
            score=float(alinhamento.score),
            identity_percent=identidade,
            coverage_percent=cobertura,
            e_value=_calcular_evalue_aproximado(alinhamento.score, len(sequence_a), len(sequence_b)),
            aligned_length=comprimento,
            aligned_sample=alinhada_a,
            aligned_reference=alinhada_b,
            match_line="".join("|" if a == b else " " for a, b in zip(alinhada_a, alinhada_b)),
        )


def _calcular_metricas(alinhada_a: str, alinhada_b: str) -> tuple[float, float, int]:
    """Retorna (identidade %, cobertura %, colunas) da região sobreposta.

    Gaps nas pontas ficam fora; gaps internos contam como diferença.
    Cobertura é a fração da menor sequência pareada com bases da outra.
    """
    colunas = list(zip(alinhada_a, alinhada_b))
    pareadas = [i for i, (a, b) in enumerate(colunas) if a != "-" and b != "-"]
    if not pareadas:
        return 0.0, 0.0, 0

    regiao = colunas[pareadas[0] : pareadas[-1] + 1]
    identidade = sum(a == b for a, b in regiao) / len(regiao) * 100
    menor = min(len(alinhada_a.replace("-", "")), len(alinhada_b.replace("-", "")))
    cobertura = len(pareadas) / menor * 100
    return round(identidade, 4), round(cobertura, 4), len(regiao)


def _calcular_evalue_aproximado(score: float, tamanho_a: int, tamanho_b: int) -> float:
    """E-value heurístico (Karlin-Altschul com constantes fixas); não equivale ao do BLAST."""
    lambda_param = 0.267
    k_param = 0.041
    return k_param * tamanho_a * tamanho_b * exp(-lambda_param * score)
