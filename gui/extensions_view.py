# gui/extensions_view.py

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox
)

from core.extension_analyzer import (
    extract_extensions
)


class ExtensionsView(QWidget):

    def __init__(self):

        super().__init__()

        self.layout = QVBoxLayout()

        self.load_button = QPushButton(
            "Analyze Extensions"
        )

        self.table = QTableWidget()

        self.layout.addWidget(
            self.load_button
        )

        self.layout.addWidget(
            self.table
        )

        self.setLayout(
            self.layout
        )

        self.load_button.clicked.connect(
            self.load_extensions
        )

    def load_extensions(self):

        dataframe = extract_extensions()

        if dataframe is None:

            QMessageBox.warning(
                self,
                "Error",
                "Extensions not found"
            )

            return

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