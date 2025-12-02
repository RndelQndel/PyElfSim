# src/pyelfsim/data/datatypes.py

from dataclasses import dataclass

@dataclass
class Instruction:
    address:    int
    opcode:     int
    mnemonic:   str
    size:       int = 4

    def __repr__(self):
        if self.size == 4:
            ret = f"<Inst 0x{self.address:08x} "
        else:
            ret = f"<Inst 0x{self.address:04x} "
        return ret + f"{self.mnemonic} 0x{self.opcode:0{self.size * 2}x}>"