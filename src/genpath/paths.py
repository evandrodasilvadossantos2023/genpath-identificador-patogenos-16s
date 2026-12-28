# GenPath - Desenvolvido por Evandro Santos
"""Caminhos padrão, no código-fonte e no executável."""

import sys
from pathlib import Path

if getattr(sys, "frozen", False):
    # Executável: recursos ficam na pasta temporária do PyInstaller; saídas, na pasta do usuário.
    PROJECT_ROOT = Path(sys._MEIPASS)
    USER_DIR = Path.home() / "GenPath"
else:
    PROJECT_ROOT = Path(__file__).resolve().parents[2]
    USER_DIR = PROJECT_ROOT

DEFAULT_DATABASE = PROJECT_ROOT / "data" / "reference.fasta"
SAMPLE_INPUT = PROJECT_ROOT / "data" / "sample_input.fasta"
ICON_PATH = PROJECT_ROOT / "assets" / "dna_icon.svg"
LOG_DIR = USER_DIR / "logs"
OUTPUT_DIR = USER_DIR / "output"
