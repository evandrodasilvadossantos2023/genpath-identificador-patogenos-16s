# GenPath - Desenvolvido por Evandro Santos
"""Ponto de entrada do GenPath: sem argumentos abre a GUI; com argumentos executa a CLI."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))


def selftest() -> int:
    """Confere se um executável recém-gerado abre a janela, analisa a amostra e gera o PDF."""
    import tempfile

    from PySide6.QtWidgets import QApplication

    from genpath.paths import SAMPLE_INPUT
    from genpath.view.gui.window import GenPathMainWindow

    app = QApplication([])
    window = GenPathMainWindow()
    window.show()
    app.processEvents()
    model = window.controller.analyze_sequence_text(SAMPLE_INPUT.read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory() as folder:
        window.controller.export_pdf(model, str(Path(folder) / "laudo.pdf"))
    window.close()
    return 0 if model.result.species == "coli" else 1


def main(argv: list[str]) -> int:
    if argv == ["--selftest"]:
        return selftest()
    # O executável é só a interface gráfica (não há console para a CLI).
    if getattr(sys, "frozen", False):
        argv = []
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
