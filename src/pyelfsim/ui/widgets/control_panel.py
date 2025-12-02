# src/pyelfsim/ui/widgets/control_panel.py

from PyQt6.QtWidgets import QWidget, QHBoxLayout, QPushButton

class ControlPanel(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        button_style = """
            QPushButton {
                background-color: #007ACC; /* VS Code 블루 */
                color: white;
                border: none;
                border-radius: 6px; /* 둥근 모서리 */
                padding: 8px 16px;
                font-family: "Segoe UI", "Helvetica Neue", sans-serif;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0098FF; /* 호버 시 밝게 */
            }
            QPushButton:pressed {
                background-color: #005A9E; /* 클릭 시 어둡게 */
            }
        """

        self.layout = QHBoxLayout()
        self.layout.setContentsMargins(5, 5, 5, 5)
        self.layout.setSpacing(10)
        self.setLayout(self.layout)

        self.btn_step = QPushButton("Step Into (F7)")
        self.btn_step.setShortcut("F7")
        self.btn_step.setMinimumHeight(40)

        self.btn_step.setStyleSheet(button_style)
        self.layout.addWidget(self.btn_step)

        self.btn_run = QPushButton("Run (F9)")
        self.btn_run.setShortcut("F9")
        self.btn_run.setMinimumHeight(40)
        self.btn_run.setStyleSheet(button_style)
        self.layout.addWidget(self.btn_run)

        self.btn_reset = QPushButton("Reset")
        self.btn_reset.setMinimumHeight(40)
        self.btn_reset.setStyleSheet(button_style)
        self.layout.addWidget(self.btn_reset)

        self.layout.addStretch()