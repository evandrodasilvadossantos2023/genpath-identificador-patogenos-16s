# GenPath - Desenvolvido por Evandro Santos
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from genpath.core.alignment import GlobalAligner
from genpath.data.repository import LocalFastaRepository
from genpath.paths import DEFAULT_DATABASE
from genpath.service.diagnosis_service import DiagnosisService
from genpath.service.report import PdfReportGenerator
from genpath.utils.parser import SequenceParsingError, carregar_sequencia_paciente, extrair_sequencia
from genpath.view.cli import run_cli

SAMPLE = carregar_sequencia_paciente(str(ROOT / "data" / "sample_input.fasta"))


def diagnose(sequence, database=DEFAULT_DATABASE):
    return DiagnosisService(LocalFastaRepository(str(database)), GlobalAligner()).diagnosticar(sequence)


class AlignmentTest(unittest.TestCase):
    def test_partial_read_is_not_penalized_at_the_ends(self):
        result = GlobalAligner().align("CCGTAA", "TTTTCCGTAAGGGG")
        self.assertEqual((result.identity_percent, result.coverage_percent), (100.0, 100.0))

    def test_internal_gap_lowers_identity(self):
        result = GlobalAligner().align("ACGTACGTGGACGTACGT", "ACGTACGTACGTACGT")
        self.assertLess(result.identity_percent, 100.0)


class DiagnosisTest(unittest.TestCase):
    def test_sample_is_identified(self):
        result = diagnose(SAMPLE)
        self.assertEqual((result.genus, result.species), ("Escherichia", "coli"))
        self.assertEqual(result.classification, "Espécie confirmada")

    def test_short_sequence_is_rejected(self):
        with self.assertRaises(SequenceParsingError):
            diagnose("ACGT")

    def test_low_coverage_is_inconclusive(self):
        result = diagnose("T" * 300 + SAMPLE[:60])
        self.assertTrue(result.classification.startswith("Inconclusivo"))

    def test_tie_between_species_is_inconclusive(self):
        with tempfile.TemporaryDirectory() as folder:
            database = Path(folder) / "db.fasta"
            database.write_text(f">a Genus one\n{SAMPLE}\n>b Genus two\n{SAMPLE}\n", encoding="utf-8")
            self.assertIn("empate", diagnose(SAMPLE, database).classification)


class InputAndOutputTest(unittest.TestCase):
    def test_pasted_fasta_header_is_ignored(self):
        self.assertEqual(extrair_sequencia(">x y\nac gt\n"), "ACGT")

    def test_multiple_records_are_rejected(self):
        with self.assertRaises(SequenceParsingError):
            extrair_sequencia(">a\nACGT\n>b\nACGT\n")

    def test_pdf_is_generated(self):
        with tempfile.TemporaryDirectory() as folder:
            path = PdfReportGenerator().generate(diagnose(SAMPLE), str(Path(folder) / "r.pdf"))
            self.assertTrue(Path(path).read_bytes().startswith(b"%PDF"))

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as folder:
            report = str(Path(folder) / "r.pdf")
            sample = str(ROOT / "data" / "sample_input.fasta")
            self.assertEqual(run_cli(["--input", sample, "--report", report]), 0)
            self.assertEqual(run_cli(["--input", "nao_existe.fasta"]), 1)
            self.assertEqual(run_cli(["--input", sample, "--db", "nao_existe.fasta"]), 2)


if __name__ == "__main__":
    unittest.main()
