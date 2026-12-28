"""Caminhos padrão, resolvidos a partir da raiz do projeto (e não do diretório atual)."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DATABASE = PROJECT_ROOT / "data" / "reference.fasta"
ICON_PATH = PROJECT_ROOT / "assets" / "dna_icon.svg"
LOG_DIR = PROJECT_ROOT / "logs"
