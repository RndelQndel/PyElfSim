# src/pyelfsim/core/engine.py

from unicorn import *
from unicorn.arm_const import *
from typing import Dict, List

from ..datatypes import Instruction
from ..logger import Logger

class CoreEngine:
    def __init__(self):
        self.uc = Uc(UC_ARCH_ARM, UC_MODE_ARM)
        # 1. memory mapping
        self.CODE_BASE = 0x08000000
        self.uc.mem_map(self.CODE_BASE, 2 * 1024 * 1024, UC_PROT_ALL)
        
        # stack area: from 0x20000000, 1MB
        self.STACK_BASE = 0x20000000
        self.uc.mem_map(self.STACK_BASE, 1 * 1024 * 1024, UC_PROT_ALL)
        
        # 3. register initialization
        # set SP (Stack Pointer) to the end of the stack (stack grows downwards)
        self.uc.reg_write(UC_ARM_REG_SP, self.STACK_BASE + 0x100000)
        
        # parsed instructions stored as address:instruction for lookup
        self.instruction_map: Dict[int, Instruction] = {}

    def load_instructions(self, instructions: List[Instruction]):
        self.instruction_map.clear()
        
        for inst in instructions:
            self.instruction_map[inst.address] = inst

            code_bytes = inst.opcode.to_bytes(4, byteorder='little')
            
            try:
                self.uc.mem_write(inst.address, code_bytes)
            except UcError as e:
                Logger().error(f"[Core] Memory Write Error at 0x{inst.address:X}: {e}")

    def set_pc(self, address: int):
        self.uc.reg_write(UC_ARM_REG_PC, address)

    def step(self) -> dict:
        try:
            pc = self.uc.reg_read(UC_ARM_REG_PC)

            if pc in self.instruction_map:
                self.uc.emu_start(pc, pc + 4, count=1)
            else:
                pass
                
        except UcError as e:
            Logger().error(f"[Core] Emulation Error: {e}")

        return self.get_registers()

    def get_registers(self) -> dict:
        return {
            "R0": self.uc.reg_read(UC_ARM_REG_R0),
            "R1": self.uc.reg_read(UC_ARM_REG_R1),
            "R2": self.uc.reg_read(UC_ARM_REG_R2),
            "PC": self.uc.reg_read(UC_ARM_REG_PC),
            "SP": self.uc.reg_read(UC_ARM_REG_SP),
            "LR": self.uc.reg_read(UC_ARM_REG_LR),
        }