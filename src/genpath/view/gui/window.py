# GenPath - Desenvolvido por Evandro Santos
import logging

from PyQt6.QtCore import QObject, Qt, QThread, pyqtSignal
from PyQt6.QtGui import QColor, QFontDatabase, QIcon, QTextCharFormat, QTextCursor
from PyQt6.QtWidgets import (
    QCheckBox,
    QFileDialog,
    QFrame,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QProgressBar,
    QPushButton,
    QSplitter,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from genpath import CREDITS
from genpath.paths import DEFAULT_DATABASE, ICON_PATH, OUTPUT_DIR
from genpath.service.report import ReportGenerationError
from genpath.view.gui.controller import GenPathGuiController
from genpath.view.gui.model import DiagnosticViewModel, confidence_color

LOGGER = logging.getLogger(__name__)


class DropZoneFrame(QFrame):
    """Área de arrastar e soltar arquivo para importação de sequência."""

    fileDropped = pyqtSignal(str)

    def __init__(self) -> None:
        super().__init__()
        self.setAcceptDrops(True)
        self.setFrameShape(QFrame.Shape.StyledPanel)
        self.setStyleSheet(
            "QFrame { border: 2px dashed #4A6FA5; border-radius: 8px; background-color: #F8FAFC; }"
        )
        layout = QVBoxLayout(self)
        self.label = QLabel("Arraste e solte o arquivo .fasta/.txt aqui")
        self.label.setStyleSheet("font-size: 13px; color: #1F3A5F; border: none;")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.label)

    def dragEnterEvent(self, event) -> None:
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
        else:
            event.ignore()

    def dropEvent(self, event) -> None:
        urls = event.mimeData().urls()
        if not urls:
            return
        caminho = urls[0].toLocalFile()
        if caminho:
            self.fileDropped.emit(caminho)


class AnalysisWorker(QObject):
    """Worker em thread separada para manter GUI responsiva durante análise."""

    finished = pyqtSignal(object)
    failed = pyqtSignal(str)

    def __init__(self, controller: GenPathGuiController, sequence_text: str) -> None:
        super().__init__()
        self.controller = controller
        self.sequence_text = sequence_text

    def run(self) -> None:
        try:
            self.finished.emit(self.controller.analyze_sequence_text(self.sequence_text))
        except Exception as error:
            LOGGER.exception("Falha durante processamento de análise")
            self.failed.emit(str(error))


class GenPathMainWindow(QMainWindow):
    """Tela principal do dashboard científico do GenPath."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle(f"GenPath - Identificador de Patógenos via 16S rRNA | {CREDITS}")
        self.resize(1320, 817)
        if ICON_PATH.exists():
            self.setWindowIcon(QIcon(str(ICON_PATH)))

        self.controller = GenPathGuiController(str(DEFAULT_DATABASE))
        self.current_model: DiagnosticViewModel | None = None
        self.analysis_thread: QThread | None = None
        self._is_formatting_sequence = False

        self._setup_ui()
        self._apply_light_theme()

    def _setup_ui(self) -> None:
        container = QWidget()
        root_layout = QVBoxLayout(container)

        header = QHBoxLayout()
        title = QLabel("Dashboard GenPath")
        title.setStyleSheet("font-size: 20px; font-weight: 600;")
        self.dark_mode_toggle = QCheckBox("Modo escuro")
        self.dark_mode_toggle.toggled.connect(self._toggle_theme)
        header.addWidget(title)
        header.addStretch()
        header.addWidget(self.dark_mode_toggle)

        root_layout.addLayout(header)

        splitter = QSplitter()
        splitter.addWidget(self._build_import_validation_panel())
        splitter.addWidget(self._build_analysis_panel())
        splitter.addWidget(self._build_reports_panel())
        splitter.setSizes([420, 450, 450])

        root_layout.addWidget(splitter, 1)
        credits = QLabel(CREDITS)
        credits.setAlignment(Qt.AlignmentFlag.AlignRight)
        root_layout.addWidget(credits)
        self.setCentralWidget(container)

    def _build_import_validation_panel(self) -> QWidget:
        panel = QGroupBox("A. Importação e Validação")
        layout = QVBoxLayout(panel)

        quick_actions = QHBoxLayout()
        self.select_button = QPushButton("Selecionar arquivo")
        self.select_button.clicked.connect(self._select_file)
        self.analyze_button = QPushButton("Analisar")
        self.analyze_button.clicked.connect(self._start_analysis)
        quick_actions.addWidget(self.select_button)
        quick_actions.addWidget(self.analyze_button)

        self.dropzone = DropZoneFrame()
        self.dropzone.fileDropped.connect(self._on_file_received)

        self.file_label = QLabel("Nenhum arquivo selecionado")
        self.file_label.setWordWrap(True)

        self.sequence_view = QTextEdit()
        self.sequence_view.setReadOnly(False)
        self.sequence_view.setPlaceholderText("A sequência carregada será exibida aqui. Você também pode colar uma sequência manualmente.")
        self.sequence_view.textChanged.connect(self._on_sequence_text_changed)

        layout.addLayout(quick_actions)
        layout.addWidget(self.dropzone)
        layout.addWidget(self.file_label)
        layout.addWidget(QLabel("Visualizador de sequência"))
        layout.addWidget(self.sequence_view)

        return panel

    def _build_analysis_panel(self) -> QWidget:
        panel = QGroupBox("B. Painel de Análise Comparativa")
        layout = QVBoxLayout(panel)

        self.processing_bar = QProgressBar()
        self.processing_bar.setVisible(False)
        self.processing_bar.setFormat("Processando alinhamento genômico...")

        self.identity_meter = QProgressBar()
        self.identity_meter.setRange(0, 100)
        self.identity_meter.setValue(0)
        self.identity_meter.setFormat("Identidade: 0%")

        self.alignment_view = QTextEdit()
        self.alignment_view.setReadOnly(True)
        # Fonte monoespaçada e sem quebra automática mantêm as bases alinhadas em colunas.
        self.alignment_view.setFont(QFontDatabase.systemFont(QFontDatabase.SystemFont.FixedFont))
        self.alignment_view.setLineWrapMode(QTextEdit.LineWrapMode.NoWrap)
        self.alignment_view.setPlaceholderText("A visualização de alinhamento será exibida aqui.")

        layout.addWidget(self.processing_bar)
        layout.addWidget(QLabel("Indicador de confiança (0-100%)"))
        layout.addWidget(self.identity_meter)
        layout.addWidget(QLabel("Emparelhamento (Amostra x Referência)"))
        layout.addWidget(self.alignment_view)
        return panel

    def _build_reports_panel(self) -> QWidget:
        panel = QGroupBox("C. Central de Relatórios")
        layout = QVBoxLayout(panel)

        self.report_preview = QTextEdit()
        self.report_preview.setReadOnly(True)
        self.report_preview.setPlaceholderText("Preview do laudo será exibido após a análise.")

        self.export_button = QPushButton("Exportar laudo PDF")
        self.export_button.clicked.connect(self._export_report)

        self.history_table = QTableWidget(0, 3)
        self.history_table.setHorizontalHeaderLabels(["Patógeno", "Classificação", "Identidade"])
        self.history_table.horizontalHeader().setStretchLastSection(True)

        layout.addWidget(QLabel("Preview do laudo"))
        layout.addWidget(self.report_preview)
        layout.addWidget(self.export_button)
        layout.addWidget(QLabel("Últimos diagnósticos"))
        layout.addWidget(self.history_table)
        return panel

    def _select_file(self) -> None:
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Selecionar sequência",
            "",
            "Sequências (*.fasta *.fa *.fna *.txt)",
        )
        if file_path:
            self._on_file_received(file_path)

    def _on_file_received(self, file_path: str) -> None:
        # Limpa antes: se a leitura falhar, a sequência anterior não pode ficar para análise.
        self.sequence_view.clear()
        try:
            sequence_raw, invalid_indexes = self.controller.load_sequence_preview(file_path)
        except Exception as error:
            self.file_label.setText("Nenhum arquivo selecionado")
            LOGGER.exception("Falha ao carregar visualização da sequência")
            self._show_error(f"Não foi possível carregar o arquivo.\nDetalhe: {error}")
            return

        self.file_label.setText(file_path)
        self.sequence_view.setPlainText(sequence_raw)
        self._highlight_invalid_bases(invalid_indexes)

    def _start_analysis(self) -> None:
        sequence_text = self.sequence_view.toPlainText().strip()
        if not sequence_text:
            self._show_error("Selecione um arquivo .fasta/.txt ou cole uma sequência para iniciar a análise.")
            return

        self.processing_bar.setVisible(True)
        self.processing_bar.setRange(0, 0)
        self._set_busy(True)

        self.analysis_thread = QThread()
        self.worker = AnalysisWorker(self.controller, sequence_text)
        self.worker.moveToThread(self.analysis_thread)

        self.analysis_thread.started.connect(self.worker.run)
        self.worker.finished.connect(self._on_analysis_success)
        self.worker.failed.connect(self._on_analysis_failure)

        self.worker.finished.connect(self.analysis_thread.quit)
        self.worker.failed.connect(self.analysis_thread.quit)
        self.analysis_thread.finished.connect(self.worker.deleteLater)

        self.analysis_thread.start()

    def _set_busy(self, busy: bool) -> None:
        for widget in (self.analyze_button, self.select_button, self.dropzone):
            widget.setEnabled(not busy)

    def closeEvent(self, event) -> None:
        # Destruir uma QThread em execução derruba o processo.
        if self.analysis_thread is not None:
            self.analysis_thread.quit()
            self.analysis_thread.wait()
        super().closeEvent(event)

    def _on_analysis_success(self, model: DiagnosticViewModel) -> None:
        result = model.result
        self.current_model = model
        self.processing_bar.setVisible(False)
        self._set_busy(False)

        self.identity_meter.setValue(int(result.identity_percent))
        self.identity_meter.setFormat(f"Identidade: {result.identity_percent:.2f}%")
        meter_color = confidence_color(result.identity_percent)
        if result.classification.startswith("Inconclusivo"):
            meter_color = confidence_color(0.0)
        self.identity_meter.setStyleSheet(
            f"QProgressBar::chunk {{ background-color: {meter_color}; }}"
        )

        self.alignment_view.setPlainText(
            _format_alignment(result.aligned_sample, result.match_line, result.aligned_reference)
        )

        self.report_preview.setPlainText(
            "Resumo pré-laudo\n"
            f"Patógeno mais próximo: {model.pathogen_name}\n"
            f"Classificação: {result.classification}\n"
            f"Score de alinhamento: {result.score:.2f}\n"
            f"Índice de identidade: {result.identity_percent:.2f}%\n"
            f"Cobertura: {result.coverage_percent:.2f}%\n"
            f"Referência: {model.reference_note}\n"
            f"Registro: {result.matched_record_id}"
        )

        self._refresh_history_table()

    def _on_analysis_failure(self, error_message: str) -> None:
        self.processing_bar.setVisible(False)
        self._set_busy(False)
        # Um resultado antigo não pode ser exportado como se fosse desta entrada.
        self.current_model = None
        self.alignment_view.clear()
        self.report_preview.clear()
        self.identity_meter.setValue(0)
        self.identity_meter.setFormat("Identidade: 0%")
        self._show_error(f"Falha no processamento da sequência: {error_message}")

    def _on_sequence_text_changed(self) -> None:
        if self._is_formatting_sequence:
            return
        sequence_text = "".join(self.sequence_view.toPlainText().split()).upper()
        invalid_indexes = [
            indice for indice, base in enumerate(sequence_text) if base not in {"A", "T", "C", "G"}
        ]
        self._highlight_invalid_bases(invalid_indexes)

    def _highlight_invalid_bases(self, invalid_indexes: list[int]) -> None:
        self._is_formatting_sequence = True
        try:
            cursor = self.sequence_view.textCursor()
            posicao_cursor = cursor.position()

            texto = "".join(self.sequence_view.toPlainText().split()).upper()
            if self.sequence_view.toPlainText() != texto:
                self.sequence_view.blockSignals(True)
                self.sequence_view.setPlainText(texto)
                self.sequence_view.blockSignals(False)

            # Formato vazio: a cor do texto vem do tema (claro ou escuro).
            default_format = QTextCharFormat()

            invalid_format = QTextCharFormat()
            invalid_format.setForeground(QColor("#C62828"))
            invalid_format.setBackground(QColor("#FFEBEE"))

            document_cursor = QTextCursor(self.sequence_view.document())
            document_cursor.select(QTextCursor.SelectionType.Document)
            document_cursor.setCharFormat(default_format)

            for indice in invalid_indexes:
                bad_cursor = QTextCursor(self.sequence_view.document())
                bad_cursor.setPosition(indice)
                bad_cursor.movePosition(QTextCursor.MoveOperation.NextCharacter, QTextCursor.MoveMode.KeepAnchor)
                bad_cursor.setCharFormat(invalid_format)

            final_cursor = self.sequence_view.textCursor()
            final_cursor.setPosition(min(posicao_cursor, len(texto)))
            self.sequence_view.setTextCursor(final_cursor)
        finally:
            self._is_formatting_sequence = False

    def _refresh_history_table(self) -> None:
        history = self.controller.history()
        self.history_table.setRowCount(len(history))
        for row, item in enumerate(history):
            self.history_table.setItem(row, 0, QTableWidgetItem(item.pathogen_name))
            self.history_table.setItem(row, 1, QTableWidgetItem(item.classification))
            self.history_table.setItem(row, 2, QTableWidgetItem(f"{item.identity_percent:.2f}%"))

    def _export_report(self) -> None:
        if self.current_model is None:
            self._show_error("Realize uma análise antes de exportar o laudo.")
            return

        default_name = OUTPUT_DIR / "laudo_gui_genpath.pdf"
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        output_file, _ = QFileDialog.getSaveFileName(
            self,
            "Salvar laudo em PDF",
            str(default_name),
            "PDF (*.pdf)",
        )
        if not output_file:
            return

        try:
            generated = self.controller.export_pdf(self.current_model, output_file)
            QMessageBox.information(self, "Laudo gerado", f"PDF salvo com sucesso em:\n{generated}")
        except ReportGenerationError as error:
            LOGGER.exception("Falha de exportação PDF")
            self._show_error(f"Falha ao exportar PDF: {error}")

    def _show_error(self, message: str) -> None:
        QMessageBox.critical(self, "Erro", message)

    def _toggle_theme(self, enabled: bool) -> None:
        if enabled:
            self._apply_dark_theme()
            return
        self._apply_light_theme()

    def _apply_light_theme(self) -> None:
        self.setStyleSheet(
            "QMainWindow { background: #F4F7FB; color: #1B2A41; }"
            "QGroupBox { background: #FFFFFF; border: 1px solid #C9D6E3; border-radius: 8px; margin-top: 12px; }"
            "QGroupBox::title { subcontrol-origin: margin; left: 10px; padding: 0 5px; color: #1B2A41; }"
            "QPushButton { background: #1B3A6B; color: #FFFFFF; border-radius: 6px; padding: 6px 10px; }"
            "QPushButton:hover { background: #244C89; }"
            "QTextEdit, QTableWidget { background: #FFFFFF; color: #1B2A41; border: 1px solid #CAD5E2; }"
        )

    def _apply_dark_theme(self) -> None:
        self.setStyleSheet(
            "QMainWindow { background: #0E1A2B; color: #E8EDF5; }"
            "QGroupBox { background: #16263C; border: 1px solid #2E4059; border-radius: 8px; margin-top: 12px; color: #E8EDF5; }"
            "QGroupBox::title { subcontrol-origin: margin; left: 10px; padding: 0 5px; color: #D6E2F0; }"
            "QPushButton { background: #274D7E; color: #FFFFFF; border-radius: 6px; padding: 6px 10px; }"
            "QPushButton:hover { background: #2F5C95; }"
            "QTextEdit, QTableWidget { background: #1A2C44; color: #E8EDF5; border: 1px solid #2F4764; }"
            "QLabel, QCheckBox { color: #E8EDF5; }"
            "QHeaderView::section { background: #274D7E; color: #FFFFFF; }"
            "DropZoneFrame QLabel { color: #1F3A5F; }"
        )


def _format_alignment(sample: str, matches: str, reference: str, width: int = 40) -> str:
    """Quebra o alinhamento completo em blocos de três linhas."""
    blocks = [
        f"Amostra     {sample[i:i + width]}\n"
        f"            {matches[i:i + width]}\n"
        f"Referência  {reference[i:i + width]}"
        for i in range(0, len(sample), width)
    ]
    return "\n\n".join(blocks)
