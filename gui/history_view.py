# gui/history_view.py

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox
)

from core.chrome_parser import get_history

# from core.cache_analyzer import (
#     get_downloads
# )

from core.download_analyzer import (
    get_downloads
)

from core.cookies_analyzer import (
    analyze_cookies
)


class HistoryView(QWidget):

    def __init__(self):

        super().__init__()

        self.layout = QVBoxLayout()

        self.load_button = QPushButton(
            "Load Chrome History"
        )

        self.downloads_button = QPushButton(
            "Analyze Downloads"
        )
        
        self.cookies_button = QPushButton(
        "Analyze Cookies"
        )

        self.table = QTableWidget()

        self.layout.addWidget(
            self.load_button
        )

        self.layout.addWidget(
            self.downloads_button
        )
        
        self.layout.addWidget(
        self.cookies_button
        )

        self.layout.addWidget(
            self.table
        )

        self.setLayout(
            self.layout
        )

        self.load_button.clicked.connect(
            self.load_history
        )

        self.downloads_button.clicked.connect(
            self.load_downloads
        )
        
        self.cookies_button.clicked.connect(
        self.load_cookies
        )

        self.current_dataframe = None



    def load_cookies(self):

        dataframe = analyze_cookies()

        if dataframe is None:

            QMessageBox.warning(
                self,
                "Error",
                "No cookies found"
            )

            return

        self.load_dataframe(
            dataframe
        )
    
    def load_history(self):

        dataframe = get_history()

        if dataframe is None:

            QMessageBox.warning(
                self,
                "Error",
                "Chrome history not found"
            )

            return

        self.current_dataframe = dataframe

        self.load_dataframe(
            dataframe
        )

    def load_downloads(self):

        dataframe = get_downloads()

        if dataframe is None:

            QMessageBox.warning(
                self,
                "Error",
                "No downloads found"
            )

            return

        self.load_dataframe(
            dataframe
        )

    def load_dataframe(self, dataframe):

        self.table.setRowCount(
            len(dataframe)
        )

        self.table.setColumnCount(
            len(dataframe.columns)
        )

        self.table.setHorizontalHeaderLabels(
            dataframe.columns
        )

        for row in range(len(dataframe)):

            for col in range(len(dataframe.columns)):

                item = QTableWidgetItem(
                    str(dataframe.iat[row, col])
                )

                self.table.setItem(
                    row,
                    col,
                    item
                )

        self.table.resizeColumnsToContents()