from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QMainWindow,
    QPushButton,
    QStatusBar,
    QToolBar,
    QVBoxLayout,
    QWidget,
)


class MainWindow(QMainWindow):
    def __init__(self, settings: dict[str, str]) -> None:
        super().__init__()
        self.settings = settings

        self.setWindowTitle("Google Ads Tracker")
        self.resize(1200, 800)

        self._create_toolbar()
        self._create_main_layout()
        self._create_status_bar()
        self._apply_theme()

    def _create_toolbar(self) -> None:
        toolbar = QToolBar("Top Toolbar")
        toolbar.setMovable(False)

        import_button = QPushButton("Import CSV")
        data_scope_dropdown = QComboBox()
        data_scope_dropdown.addItem("Data Scope")
        export_button = QPushButton("Export")

        toolbar.addWidget(import_button)
        toolbar.addWidget(data_scope_dropdown)
        toolbar.addWidget(export_button)

        self.addToolBar(Qt.ToolBarArea.TopToolBarArea, toolbar)

    def _create_main_layout(self) -> None:
        container = QWidget()
        layout = QHBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)

        sidebar = QListWidget()
        sidebar.addItems(
            [
                "Overview",
                "Group",
                "Placement",
                "Database Explorer",
                "Import History",
                "Settings",
            ]
        )
        sidebar.setFixedWidth(220)

        main_area = QWidget()
        main_layout = QVBoxLayout(main_area)
        welcome_label = QLabel("Welcome to Google Ads Tracker")
        welcome_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(welcome_label)

        layout.addWidget(sidebar)
        layout.addWidget(main_area)
        self.setCentralWidget(container)

    def _create_status_bar(self) -> None:
        status_bar = QStatusBar()
        status_bar.showMessage("Ready")
        self.setStatusBar(status_bar)

    def _apply_theme(self) -> None:
        if self.settings.get("Theme") != "Dark":
            return

        self.setStyleSheet(
            """
            QMainWindow, QWidget {
                background-color: #1f1f1f;
                color: #f2f2f2;
            }
            QListWidget, QComboBox, QPushButton {
                background-color: #2b2b2b;
                color: #f2f2f2;
                border: 1px solid #444444;
                padding: 6px;
            }
            QListWidget::item {
                padding: 10px;
            }
            QListWidget::item:selected {
                background-color: #3d3d3d;
            }
            QToolBar {
                background-color: #252525;
                spacing: 8px;
                padding: 6px;
            }
            QStatusBar {
                background-color: #252525;
                color: #f2f2f2;
            }
            """
        )
