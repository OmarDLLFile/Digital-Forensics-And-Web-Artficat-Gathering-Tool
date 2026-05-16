# main.py

import sys
import os

from PySide6.QtWidgets import QApplication

from gui.dashboard import Dashboard


REQUIRED_FOLDERS = [

    "data/browser_dbs",
    "data/cache",
    "data/extracted",
    "data/logs",

    "reports/html",
    "reports/pdf",

    "database"
]


def create_required_folders():

    for folder in REQUIRED_FOLDERS:

        os.makedirs(folder, exist_ok=True)


def main():

    create_required_folders()

    app = QApplication(sys.argv)

    window = Dashboard()

    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":

    main()