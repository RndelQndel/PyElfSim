# src/pyelfsim/core/parser.py
import re
from typing import List, Optional
from ..datatypes import Instruction  # 방금 만든 type.py에서 불러오기

class LogParser:
    def __init__(self):
        self.pattern = re.compile(r"^\s*(0x[0-9a-fA-F]+):?\s+([0-9a-fA-F]+)\s+(.*)$")

    def parse_line(self, line: str) -> Optional[Instruction]:
        line = line.strip()
        if not line:
            return None

        match = self.pattern.match(line)
        if match:
            addr_str, opcode_str, mnemonic = match.groups()
            return Instruction(
                address=int(addr_str, 16),
                opcode=int(opcode_str, 16),
                mnemonic=mnemonic.strip(),
                size=4
            )
        return None

    def parse_text(self, text: str) -> List[Instruction]:
        instructions = []
        for line in text.splitlines():
            inst = self.parse_line(line)
            if inst:
                instructions.append(inst)
        return instructions