# src/pyelfsim/ui/main_window.py

from PyQt6.QtWidgets import (QMainWindow, QDockWidget, QMessageBox, QWidget)
from PyQt6.QtCore import Qt

from ..model.appmodel import AppModel
from .widgets import CodeView, RegView, ControlPanel 

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyElfSim - Alpha")
        self.resize(1200, 800)

        self.model = AppModel()
        self.engine = self.model.get_engine()
        self.logger = self.model.logger

        self._init_ui()

        self._load_dummy_data()

    def _init_ui(self):
        self.dock_control = QDockWidget("Controls", self)
        self.control_panel = ControlPanel()
        self.dock_control.setWidget(self.control_panel)

        self.dock_control.setTitleBarWidget(QWidget()) 

        self.dock_control.setFeatures(QDockWidget.DockWidgetFeature.NoDockWidgetFeatures)
        self.addDockWidget(Qt.DockWidgetArea.TopDockWidgetArea, self.dock_control)

        self.control_panel.btn_step.clicked.connect(self.on_step_click)
        self.control_panel.btn_run.clicked.connect(self.on_run_click)
        self.control_panel.btn_reset.clicked.connect(self.on_reset_click)

        self.code_view = CodeView()
        self.setCentralWidget(self.code_view)

        self.dock_regs = QDockWidget("Registers", self)
        self.reg_view = RegView()
        self.dock_regs.setWidget(self.reg_view)
        self.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.dock_regs)


    def _load_dummy_data(self):
        from pyelfsim.core.parser import LogParser
        DUMMY_LOG = """
          0x08000000: E3A00005    MOV R0, #5
          0x08000004: E2801001    ADD R1, R0, #1
          0x08000008: E1A02001    MOV R2, R1
        """
        parser = LogParser()
        instructions = parser.parse_text(DUMMY_LOG)
        
        self.engine.load_instructions(instructions)
        self.engine.set_pc(0x08000000)
        
        self.code_view.set_instructions(instructions)
        self.update_ui_state()

    def on_step_click(self):
        try:
            self.engine.step()
            self.update_ui_state()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def on_run_click(self):
        QMessageBox.information(self, "Info", "Run feature will be implemented soon!")

    def on_reset_click(self):
        self.engine.set_pc(0x08000000)
        self.update_ui_state()

    def update_ui_state(self):
        regs = self.engine.get_registers()
        self.reg_view.update_state(regs)
        
        current_pc = regs.get("PC", 0)
        self.code_view.highlight_pc(current_pc)