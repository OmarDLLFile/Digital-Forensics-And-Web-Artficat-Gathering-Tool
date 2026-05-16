# gui/analytics_dashboard.py

import matplotlib
matplotlib.use("QtAgg")

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QGridLayout
)

from PySide6.QtCore import Qt

from core.chrome_parser import get_history
from core.download_analyzer import get_downloads


class AnalyticsDashboard(QWidget):

    def __init__(self):
        super().__init__()

        self.layout = QVBoxLayout()

        self.title = QLabel("Browser Forensics Analytics")
        self.refresh_button = QPushButton("Refresh Analytics")

        # ---------- Grid ----------
        self.grid = QGridLayout()

        # ---------- Figures ----------
        self.figure1 = Figure()
        self.canvas1 = FigureCanvas(self.figure1)

        self.figure2 = Figure()
        self.canvas2 = FigureCanvas(self.figure2)

        self.figure3 = Figure()
        self.canvas3 = FigureCanvas(self.figure3)

        self.figure4 = Figure()
        self.canvas4 = FigureCanvas(self.figure4)

        # ---------- Add to Grid ----------
        self.grid.addWidget(self.canvas1, 0, 0)
        self.grid.addWidget(self.canvas2, 0, 1)
        self.grid.addWidget(self.canvas3, 1, 0)
        self.grid.addWidget(self.canvas4, 1, 1)

        # ---------- Layout ----------
        self.layout.addWidget(self.title)
        self.layout.addWidget(self.refresh_button)
        self.layout.addLayout(self.grid)

        self.setLayout(self.layout)

        self.refresh_button.clicked.connect(self.generate_analytics)

        self.generate_analytics()

    def generate_analytics(self):
        self.plot_history_stats()
        self.plot_threat_stats()
        self.plot_download_stats()
        self.plot_top_domains()

    def plot_history_stats(self):
        df = get_history()
        if df is None:
            return

        self.figure1.clear()
        ax = self.figure1.add_subplot(111)

        suspicious_count = df["suspicious"].sum()
        safe_count = len(df) - suspicious_count

        ax.pie(
            [suspicious_count, safe_count],
            labels=["Suspicious", "Safe"],
            autopct="%1.1f%%"
        )

        ax.set_title("Threat Distribution")
        self.canvas1.draw()

    def plot_threat_stats(self):
        df = get_history()
        if df is None:
            return

        self.figure2.clear()
        ax = self.figure2.add_subplot(111)

        suspicious = df[df["suspicious"] == True]
        counts = suspicious["threats"].astype(str).value_counts().head(5)

        ax.bar(counts.index, counts.values)
        ax.set_title("Top Threat Indicators")
        ax.tick_params(axis="x", rotation=20)

        self.canvas2.draw()

    def plot_download_stats(self):
        df = get_downloads()
        if df is None:
            return

        self.figure3.clear()
        ax = self.figure3.add_subplot(111)

        suspicious_count = df["suspicious"].sum()
        safe_count = len(df) - suspicious_count

        ax.bar(
            ["Suspicious", "Safe"],
            [suspicious_count, safe_count]
        )

        ax.set_title("Downloads Analysis")
        self.canvas3.draw()

    def plot_top_domains(self):
        df = get_history()
        if df is None:
            return

        self.figure4.clear()
        ax = self.figure4.add_subplot(111)

        domains = df["url"].str.extract(r"https?://([^/]+)")[0]
        top_domains = domains.value_counts().head(5)

        ax.bar(top_domains.index, top_domains.values)
        ax.set_title("Top Visited Domains")
        ax.tick_params(axis="x", rotation=20)

        self.canvas4.draw()