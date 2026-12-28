# GenPath - Desenvolvido por Evandro Santos
from dataclasses import dataclass

from genpath.service.diagnosis_service import DiagnosticResult


@dataclass(frozen=True)
class DiagnosticViewModel:
    """Modelo de dados formatado para renderização na GUI."""

    pathogen_name: str
    reference_note: str
    result: DiagnosticResult


@dataclass(frozen=True)
class HistoryItem:
    """Linha de histórico para o dashboard."""

    pathogen_name: str
    classification: str
    identity_percent: float


def confidence_color(identidade: float) -> str:
    """Retorna cor do indicador de confiança conforme limiares clínicos."""
    if identidade > 97.0:
        return "#2E7D32"
    if identidade >= 95.0:
        return "#F9A825"
    return "#C62828"
