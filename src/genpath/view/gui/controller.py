# GenPath - Desenvolvido por Evandro Santos
from pathlib import Path

from genpath.core.alignment import GlobalAligner
from genpath.data.repository import LocalFastaRepository
from genpath.service.diagnosis_service import DiagnosisService
from genpath.service.report import PdfReportGenerator
from genpath.utils.parser import (
    carregar_sequencia_bruta,
    detectar_bases_invalidas,
    extrair_sequencia,
    validar_sequencia_dna,
)
from genpath.view.gui.model import DiagnosticViewModel, HistoryItem


class GenPathGuiController:
    """Controller MVC: media eventos da interface com os serviços de domínio."""

    def __init__(self, database_path: str) -> None:
        self.database_path = database_path
        self._history: list[HistoryItem] = []

    def load_sequence_preview(self, file_path: str) -> tuple[str, list[int]]:
        """Carrega sequência bruta e índices inválidos para visualização."""
        sequence_raw = carregar_sequencia_bruta(file_path)
        invalid_indexes = detectar_bases_invalidas(sequence_raw)
        return sequence_raw, invalid_indexes

    def analyze_sequence_text(self, sequence_text: str) -> DiagnosticViewModel:
        """Executa o diagnóstico da sequência exibida no visualizador."""
        sequence = validar_sequencia_dna(extrair_sequencia(sequence_text))
        repository = LocalFastaRepository(self.database_path)
        result = DiagnosisService(repository, GlobalAligner()).diagnosticar(sequence)

        model = DiagnosticViewModel(
            pathogen_name=f"{result.genus} {result.species}",
            reference_note=f"Banco local {Path(self.database_path).name}",
            result=result,
        )
        self._history.insert(
            0,
            HistoryItem(
                pathogen_name=model.pathogen_name,
                classification=result.classification,
                identity_percent=result.identity_percent,
            ),
        )
        self._history = self._history[:10]
        return model

    def export_pdf(self, model: DiagnosticViewModel, output_file: str) -> str:
        """Exporta laudo PDF a partir do modelo de diagnóstico."""
        return PdfReportGenerator().generate(model.result, output_file)

    def history(self) -> list[HistoryItem]:
        """Retorna histórico dos últimos diagnósticos."""
        return list(self._history)

