# src/pyelfsim/main.py
import sys
from PyQt6.QtWidgets import QApplication
from pyelfsim.ui.main_window import MainWindow

DARK_STYLESHEET = """
QMainWindow {
    background-color: #1e1e1e;
}
QDockWidget {
    color: #cccccc;
    font-weight: bold;
}
QTableWidget {
    background-color: #252526;
    color: #d4d4d4;
    gridline-color: #3e3e42;
    selection-background-color: #264f78;
}
QHeaderView::section {
    background-color: #333333;
    color: #cccccc;
    padding: 4px;
    border: 1px solid #3e3e42;
}
QWidget {
    color: #cccccc; /* 기본 글자색 */
}
"""

def main():
    app = QApplication(sys.argv)
    app.setApplicationName("PyElfSim")
    app.setStyleSheet(DARK_STYLESHEET)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()