
import os
import sys
import shutil
import threading
from pathlib import Path

from werkzeug.serving import make_server

from PySide6.QtCore import QUrl
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtWebEngineWidgets import QWebEngineView

from app import create_app


def get_data_directory():
    """Return SupplyGuard's permanent Windows data directory."""

    local_app_data = os.environ.get("LOCALAPPDATA")

    if local_app_data:
        base_directory = Path(local_app_data)
    else:
        base_directory = Path.home() / "AppData" / "Local"

    data_directory = base_directory / "SupplyGuard"
    data_directory.mkdir(parents=True, exist_ok=True)

    return data_directory


def migrate_existing_data(data_directory):
    """Copy existing project data without overwriting user data."""

    if getattr(sys, "frozen", False):
        source_directory = Path(sys.executable).resolve().parent
    else:
        source_directory = Path(__file__).resolve().parent

    # Preserve the existing SQLite database.
    source_database = (
        source_directory / "instance" / "supplyguard.db"
    )

    destination_database = (
        data_directory / "instance" / "supplyguard.db"
    )

    if source_database.is_file() and not destination_database.exists():
        destination_database.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        shutil.copy2(
            source_database,
            destination_database
        )

    # Preserve existing uploads and generated reports.
    for folder_name in ("uploads", "reports"):

        source_folder = source_directory / folder_name
        destination_folder = data_directory / folder_name

        if source_folder.is_dir() and not destination_folder.exists():
            shutil.copytree(
                source_folder,
                destination_folder
            )


class SupplyGuardDesktop(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("SupplyGuard | Security Platform")
        self.resize(1440, 900)
        self.setMinimumSize(1000, 650)

        # Prepare permanent application storage.
        self.data_directory = get_data_directory()

        # Copy existing data on first launch only.
        migrate_existing_data(self.data_directory)

        # Create Flask using permanent storage.
        self.flask_app = create_app(
            data_dir=str(self.data_directory)
        )

        # Start Flask on an available local port.
        self.server = make_server(
            "127.0.0.1",
            0,
            self.flask_app,
            threaded=True
        )

        self.server_thread = threading.Thread(
            target=self.server.serve_forever,
            daemon=True
        )

        self.server_thread.start()

        # Display the existing SupplyGuard interface.
        self.browser = QWebEngineView()
        self.setCentralWidget(self.browser)

        port = self.server.server_port

        self.browser.setUrl(
            QUrl(f"http://127.0.0.1:{port}/")
        )

    def closeEvent(self, event):

        self.server.shutdown()
        self.server.server_close()
        self.server_thread.join(timeout=3)

        event.accept()


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = SupplyGuardDesktop()
    window.show()

    sys.exit(app.exec())
