# gui/cache_view.py

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox,
    QLabel,
    QGroupBox,
    QHeaderView,
    QLineEdit,
    QCheckBox
)

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QColor

from core.cache_analyzer import analyze_cache
from core.download_analyzer import get_downloads


class CacheView(QWidget):

    def __init__(self):
        super().__init__()

        self.current_dataframe = None

        self.layout = QVBoxLayout()

        # ───────── Summary ─────────
        self.summary_group = QGroupBox("Cache Summary")
        self.summary_layout = QHBoxLayout()

        self.lbl_total_files = QLabel("Files: —")
        self.lbl_total_size = QLabel("Total Size: —")
        self.lbl_suspicious = QLabel("Suspicious: —")
        self.lbl_top_ext = QLabel("Top Extensions: —")

        for lbl in [
            self.lbl_total_files,
            self.lbl_total_size,
            self.lbl_suspicious,
            self.lbl_top_ext
        ]:
            self.summary_layout.addWidget(lbl)

        self.summary_group.setLayout(self.summary_layout)

        # ───────── Controls ─────────
        self.btn_layout = QHBoxLayout()

        self.btn_scan_cache = QPushButton("Scan Cache Files")
        self.btn_scan_downloads = QPushButton("Analyze Downloads")

        self.btn_filter_suspicious = QCheckBox("Show Suspicious Only")

        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Search filename or path...")

        self.btn_layout.addWidget(self.btn_scan_cache)
        self.btn_layout.addWidget(self.btn_scan_downloads)
        self.btn_layout.addWidget(self.btn_filter_suspicious)
        self.btn_layout.addWidget(self.search_box)

        # ───────── Table ─────────
        self.table = QTableWidget()
        self.table.setAlternatingRowColors(True)

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.table.setSortingEnabled(True)

        # ───────── Status ─────────
        self.status_label = QLabel("Ready — press a button to start analysis.")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # ───────── Layout ─────────
        self.layout.addWidget(self.summary_group)
        self.layout.addLayout(self.btn_layout)
        self.layout.addWidget(self.table)
        self.layout.addWidget(self.status_label)

        self.setLayout(self.layout)

        # ───────── Debounce Timer (IMPORTANT) ─────────
        self.search_timer = QTimer()
        self.search_timer.setSingleShot(True)
        self.search_timer.timeout.connect(self.apply_filter)

        # ───────── Signals ─────────
        self.btn_scan_cache.clicked.connect(self.load_cache)
        self.btn_scan_downloads.clicked.connect(self.load_downloads)

        self.btn_filter_suspicious.stateChanged.connect(self.apply_filter)

        self.search_box.textChanged.connect(self.start_search_timer)

    # ─────────────────────────────
    # Debounce search
    # ─────────────────────────────
    def start_search_timer(self):
        self.search_timer.start(300)

    # ─────────────────────────────
    # Load cache
    # ─────────────────────────────
    def load_cache(self):

        self.status_label.setText("Scanning cache...")

        dataframe = analyze_cache()

        if dataframe is None:
            QMessageBox.warning(self, "Not Found", "Chrome cache not found.")
            self.status_label.setText("Cache not found.")
            return

        dataframe.columns = dataframe.columns.str.lower()

        self.current_dataframe = dataframe

        self.apply_filter()

        self.status_label.setText(
            f"Cache loaded — {len(dataframe)} files found."
        )

    # ─────────────────────────────
    # Load downloads
    # ─────────────────────────────
    def load_downloads(self):

        self.status_label.setText("Loading downloads...")

        dataframe = get_downloads()

        if dataframe is None:
            QMessageBox.warning(self, "Not Found", "Downloads not found.")
            self.status_label.setText("Downloads not found.")
            return

        dataframe.columns = dataframe.columns.str.lower()

        self.current_dataframe = dataframe

        self.apply_filter()

        suspicious_count = int(
            dataframe["suspicious"].sum()
        ) if "suspicious" in dataframe.columns else 0

        self.status_label.setText(
            f"Downloads loaded — {len(dataframe)} records, "
            f"{suspicious_count} suspicious."
        )

    # ─────────────────────────────
    # Filter (optimized)
    # ─────────────────────────────
    def apply_filter(self):

        if self.current_dataframe is None:
            return

        df = self.current_dataframe  # no copy = faster

        search_text = self.search_box.text().strip().lower()

        # fast search only key columns
        if search_text:

            cols = [c for c in ["filename", "path", "url"] if c in df.columns]

            if cols:

                mask = False

                for col in cols:
                    mask = mask | df[col].astype(str).str.lower().str.contains(
                        search_text,
                        na=False
                    )

                df = df[mask]

        # suspicious filter
        if self.btn_filter_suspicious.isChecked():
            if "suspicious" in df.columns:
                df = df[df["suspicious"] == True]

        self._load_dataframe(df)

    # ─────────────────────────────
    # Render table
    # ─────────────────────────────
    def _load_dataframe(self, df):

        self.table.setSortingEnabled(False)

        self.table.setRowCount(len(df))
        self.table.setColumnCount(len(df.columns))

        self.table.setHorizontalHeaderLabels(df.columns.tolist())

        for row in range(len(df)):
            for col in range(len(df.columns)):

                value = str(df.iat[row, col])

                item = QTableWidgetItem(value)
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)

                col_name = df.columns[col]

                if col_name == "suspicious" and value == "True":
                    item.setBackground(QColor(255, 80, 80, 90))
                    item.setForeground(QColor(200, 0, 0))

                self.table.setItem(row, col, item)

        self.table.setSortingEnabled(True)
        self.table.resizeColumnsToContents()