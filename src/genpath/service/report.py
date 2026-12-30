# GenPath - Desenvolvido por Evandro Santos
import hashlib
from pathlib import Path

from fpdf import FPDF

from genpath import CREDITS
from genpath.service.diagnosis_service import DiagnosticResult


class ReportGenerationError(Exception):
    """Erro ao gerar laudo em PDF."""


class PdfReportGenerator:
    """Gera laudo PDF com dados do diagnóstico molecular."""

    def generate(self, resultado: DiagnosticResult, output_path: str) -> str:
        """Cria arquivo PDF e retorna seu caminho."""
        try:
            destino = Path(output_path)
            destino.parent.mkdir(parents=True, exist_ok=True)

            pdf = FPDF()
            pdf.set_author(CREDITS.removeprefix("Desenvolvido por "))
            pdf.add_page()
            pdf.set_auto_page_break(auto=True, margin=15)

            pdf.set_font("Helvetica", "B", 16)
            pdf.cell(0, 10, "Laudo Molecular - GenPath", new_x="LMARGIN", new_y="NEXT")

            pdf.set_font("Helvetica", size=12)
            pdf.ln(2)
            pdf.cell(0, 8, f"Classificação: {resultado.classification}", new_x="LMARGIN", new_y="NEXT")
            pdf.cell(0, 8, f"Gênero: {resultado.genus}", new_x="LMARGIN", new_y="NEXT")
            pdf.cell(0, 8, f"Espécie: {resultado.species}", new_x="LMARGIN", new_y="NEXT")
            pdf.cell(0, 8, f"Identidade: {resultado.identity_percent:.4f}%", new_x="LMARGIN", new_y="NEXT")
            pdf.cell(0, 8, f"Cobertura: {resultado.coverage_percent:.2f}%", new_x="LMARGIN", new_y="NEXT")
            pdf.cell(0, 8, f"E-value (aproximado): {resultado.e_value:.6e}", new_x="LMARGIN", new_y="NEXT")
            pdf.cell(0, 8, f"Score de alinhamento: {resultado.score:.2f}", new_x="LMARGIN", new_y="NEXT")
            pdf.cell(0, 8, f"Registro de referência: {resultado.matched_record_id}", new_x="LMARGIN", new_y="NEXT")

            pdf.ln(5)
            pdf.set_font("Helvetica", "B", 12)
            pdf.cell(0, 8, "Notas clínicas", new_x="LMARGIN", new_y="NEXT")
            pdf.set_font("Helvetica", size=11)
            pdf.multi_cell(
                180,
                7,
                "Resultado de apoio ao diagnóstico molecular. Correlacionar com quadro clínico,"
                " antibiograma e demais exames laboratoriais. Software educacional, não validado"
                " para uso clínico.",
                new_x="LMARGIN",
                new_y="NEXT",
            )

            codigo = _gerar_codigo_verificacao(resultado)
            pdf.ln(4)
            pdf.set_font("Helvetica", "I", 10)
            pdf.cell(0, 7, f"Código de verificação (SHA-256): {codigo}", new_x="LMARGIN", new_y="NEXT")

            pdf.cell(0, 7, f"Software GenPath - {CREDITS}", new_x="LMARGIN", new_y="NEXT")

            pdf.output(str(destino))
            return str(destino)
        except Exception as erro:
            raise ReportGenerationError("Falha na geração do laudo PDF.") from erro


def _gerar_codigo_verificacao(resultado: DiagnosticResult) -> str:
    """Hash curto dos resultados, para conferência; não é assinatura digital."""
    payload = (
        f"{resultado.genus}|{resultado.species}|{resultado.identity_percent:.4f}|"
        f"{resultado.e_value:.6e}|{resultado.score:.2f}|{resultado.matched_record_id}"
    )
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16].upper()
