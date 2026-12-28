"""Ponto de entrada do GenPath: sem argumentos abre a GUI; com argumentos executa a CLI."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))


def main(argv: list[str]) -> int:
    if not argv or "--gui" in argv:
        if "--cli" in argv:
            print("Use apenas um modo de execução: --gui ou --cli")
            return 2
        from genpath.view.gui.app import run_gui

        return run_gui()

    from genpath.view.cli import run_cli

    return run_cli([arg for arg in argv if arg != "--cli"])


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
