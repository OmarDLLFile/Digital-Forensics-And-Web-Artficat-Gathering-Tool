# gui/timeline_view.py

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox
)

from core.chrome_parser import get_history

from core.timeline_generator import (
    generate_timeline
)


class TimelineView(QWidget):

    def __init__(self):

        super().__init__()

        self.layout = QVBoxLayout()

        self.generate_button = QPushButton(
            "Generate Timeline"
        )

        self.table = QTableWidget()

        self.layout.addWidget(
            self.generate_button
        )

        self.layout.addWidget(
            self.table
        )

        self.setLayout(
            self.layout
        )

        self.generate_button.clicked.connect(
            self.load_timeline
        )

    def load_timeline(self):

        dataframe = get_history()

        if dataframe is None:

            QMessageBox.warning(
                self,
                "Error",
                "No history found"
            )

            return

        timeline = generate_timeline(
            dataframe
        )

        self.table.setRowCount(
            len(timeline)
        )

        self.table.setColumnCount(
            len(timeline.columns)
        )

        self.table.setHorizontalHeaderLabels(
            timeline.columns
        )

        for row in range(len(timeline)):

            for col in range(len(timeline.columns)):

                item = QTableWidgetItem(
                    str(timeline.iat[row, col])
                )

                self.table.setItem(
                    row,
                    col,
                    item
                )

        self.table.resizeColumnsToContents()