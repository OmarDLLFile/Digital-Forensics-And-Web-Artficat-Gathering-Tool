# gui/dashboard.py

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTabWidget
)

from gui.history_view import (
    HistoryView
)

from gui.timeline_view import (
    TimelineView
)

from gui.extensions_view import (
    ExtensionsView
)

from gui.cache_view import (
    CacheView
)

from gui.analytics_dashboard import (
    AnalyticsDashboard
)


class Dashboard(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowTitle(
            "Browser Forensics Tool"
        )

        self.resize(1400, 800)

        self.layout = QVBoxLayout()

        self.title = QLabel(
            "Browser Forensics Dashboard"
        )

        self.tabs = QTabWidget()

        self.history_tab = HistoryView()

        self.timeline_tab = TimelineView()

        self.extensions_tab = ExtensionsView()
        
        self.analytics_tab = AnalyticsDashboard()

        self.cache_tab = CacheView()

        self.tabs.addTab(
            self.history_tab,
            "History"
        )

        self.tabs.addTab(
            self.timeline_tab,
            "Timeline"
        )

        self.tabs.addTab(
            self.extensions_tab,
            "Extensions"
        )
        
        self.tabs.addTab(
            self.analytics_tab,
            "Analytics"
        )

        self.tabs.addTab(
            self.cache_tab,
            "Cache Analyzer"
        )

        self.layout.addWidget(
            self.title
        )

        self.layout.addWidget(
            self.tabs
        )

        self.setLayout(
            self.layout
        )