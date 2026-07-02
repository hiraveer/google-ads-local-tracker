import sys

from PySide6.QtWidgets import QApplication

from GoogleAdsTracker.core.logging_config import configure_logging
from GoogleAdsTracker.database.connection import initialize_database
from GoogleAdsTracker.ui.main_window import MainWindow
from GoogleAdsTracker.utils.settings import load_settings


def main() -> int:
    configure_logging()
    initialize_database()
    settings = load_settings()

    app = QApplication(sys.argv)
    window = MainWindow(settings=settings)
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
