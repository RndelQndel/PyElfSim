# src/pyelfsim/ui/widgets.py
from PyQt6.QtWidgets import (QTableWidget, QTableWidgetItem, QHeaderView, 
                             QAbstractItemView)
from PyQt6.QtGui import QColor, QFont

class RegView(QTableWidget):
    """레지스터 값을 보여주는 테이블 위젯"""
    def __init__(self):
        super().__init__(0, 2) # 행 0개, 열 2개
        self.setHorizontalHeaderLabels(["Reg", "Value"])
        self.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.verticalHeader().setVisible(False)
        self.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)

    def update_state(self, registers: dict):
        """딕셔너리(R0: 값)를 받아서 갱신"""
        self.setRowCount(len(registers))
        for row, (name, value) in enumerate(registers.items()):
            self.setItem(row, 0, QTableWidgetItem(name))
            
            # 값은 16진수로 예쁘게
            val_item = QTableWidgetItem(f"0x{value:08X}")
            # 값이 바뀌었으면 빨간색으로 표시하는 로직을 나중에 여기 추가 가능
            self.setItem(row, 1, val_item)