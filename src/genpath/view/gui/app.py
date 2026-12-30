# GenPath - Desenvolvido por Evandro Santos
import logging

from PySide6.QtWidgets import QApplication

from genpath.paths import LOG_DIR
from genpath.view.gui.window import GenPathMainWindow


def run_gui() -> int:
    """Inicia aplicação GUI do GenPath."""
    _configure_logging()

    app = QApplication([])
    window = GenPathMainWindow()
    window.show()
    return app.exec()


def _configure_logging() -> None:
    """Configura log de erros da GUI em arquivo local."""
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        filename=str(LOG_DIR / "genpath_gui.log"),
        encoding="utf-8",
        level=logging.ERROR,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )
