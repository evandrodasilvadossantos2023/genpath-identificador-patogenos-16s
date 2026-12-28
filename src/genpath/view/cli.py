# GenPath - Desenvolvido por Evandro Santos
import argparse
from pathlib import Path

from genpath import CREDITS
from genpath.core.alignment import GlobalAligner
from genpath.data.repository import LocalFastaRepository, RepositoryError
from genpath.paths import DEFAULT_DATABASE
from genpath.service.diagnosis_service import DiagnosisService
from genpath.service.report import PdfReportGenerator, ReportGenerationError
from genpath.utils.parser import SequenceParsingError, carregar_sequencia_paciente


def construir_parser() -> argparse.ArgumentParser:
    """Configura parser de argumentos da CLI."""
    parser = argparse.ArgumentParser(
        prog="genpath",
        description=f"GenPath: Identificador de Patógenos via 16S rRNA. {CREDITS}.",
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Caminho do arquivo de sequência do paciente (.fasta/.fa/.fna/.txt)",
    )
    parser.add_argument(
        "--db",
        default=str(DEFAULT_DATABASE),
        help="Caminho do banco local FASTA de referência",
    )
    parser.add_argument(
        "--report",
        default=str(Path("output") / "laudo_genpath.pdf"),
        help="Caminho do laudo PDF de saída",
    )
    return parser


def run_cli(argv: list[str] | None = None) -> int:
    """Executa fluxo principal de diagnóstico via linha de comando."""
    parser = construir_parser()
    args = parser.parse_args(argv)

    try:
        sequencia_paciente = carregar_sequencia_paciente(args.input)

        repositorio = LocalFastaRepository(args.db)
        alinhador = GlobalAligner()
        servico = DiagnosisService(repositorio, alinhador)

        resultado = servico.diagnosticar(sequencia_paciente)

        gerador = PdfReportGenerator()
        caminho_pdf = gerador.generate(resultado, args.report)

        print(f"GenPath - {CREDITS}")
        print("Diagnóstico concluído com sucesso.")
        print(f"Classificação: {resultado.classification}")
        print(f"Patógeno mais provável: {resultado.genus} {resultado.species}")
        print(f"Identidade: {resultado.identity_percent:.4f}%")
        print(f"Cobertura: {resultado.coverage_percent:.2f}%")
        print(f"Laudo gerado em: {caminho_pdf}")
        return 0

    except SequenceParsingError as erro:
        print(f"[ERRO] Sequência inválida: {erro}")
        return 1
    except RepositoryError as erro:
        print(f"[ERRO] Falha no banco de dados local: {erro}")
        return 2
    except ReportGenerationError as erro:
        print(f"[ERRO] Falha ao gerar PDF: {erro}")
        return 3
    except Exception as erro:
        print(f"[ERRO] Falha inesperada: {erro}")
        return 99
