# src/pyelfsim/ui/widgets.py
from PyQt6.QtWidgets import (QTableWidget, QTableWidgetItem, QHeaderView, 
                             QAbstractItemView)
from PyQt6.QtGui import QColor, QFont

class CodeView(QTableWidget):
    """어셈블리 코드를 보여주는 테이블 위젯"""
    def __init__(self):
        super().__init__()
        self.setColumnCount(3)
        self.setHorizontalHeaderLabels(["Address", "Opcode", "Disassembly"])
        
        # 스타일 설정: 줄 단위 선택, 수정 불가, 헤더 늘리기
        self.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        
        # 폰트는 고정폭(Monospace)이 간지
        self.setFont(QFont("Consolas", 10))
        self.verticalHeader().setVisible(False) # 행 번호 숨김

    def set_instructions(self, instructions):
        """명령어 리스트를 받아서 테이블에 채움"""
        self.setRowCount(len(instructions))
        for row, inst in enumerate(instructions):
            # Address (Hex)
            self.setItem(row, 0, QTableWidgetItem(f"0x{inst.address:08X}"))
            # Opcode (Hex)
            self.setItem(row, 1, QTableWidgetItem(f"{inst.opcode:08X}"))
            # Mnemonic
            self.setItem(row, 2, QTableWidgetItem(inst.mnemonic))
            
            # 검색을 위해 아이템에 실제 주소 데이터 숨겨두기
            self.item(row, 0).setData(1, inst.address)

    def highlight_pc(self, pc_address: int):
        """현재 PC 주소에 해당하는 줄을 찾아 하이라이트"""
        # 1. 기존 선택 해제
        self.clearSelection()
        
        # 2. 해당 주소를 가진 행 찾기 (단순 순회)
        for row in range(self.rowCount()):
            item_addr = int(self.item(row, 0).text(), 16)
            if item_addr == pc_address:
                self.selectRow(row)
                self.scrollToItem(self.item(row, 0)) # 스크롤 이동
                return