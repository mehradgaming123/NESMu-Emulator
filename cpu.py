import numpy as np

class CPU6502:
    def __init__(self, ppu, controller):
        self.A = 0x00
        self.X = 0x00
        self.Y = 0x00
        self.SP = 0xFD
        self.PC = 0x8000
        self.status = 0x24
        self.memory = bytearray(65536)
        self.ppu = ppu
        self.controller = controller
        self.opcode_table = {
            0xA9: self.lda_immediate,
            0xA5: self.lda_zero_page,
            0x8D: self.sta_absolute,
            0x4C: self.jmp_absolute,
        }

    def load_rom(self, path):
        with open(path, 'rb') as f:
            rom = f.read()
            if rom[0:4] == b"NES\x1a":
                prg_size = rom[4] * 16384
                self.memory[0x8000:0x8000 + prg_size] = rom[16:16 + prg_size]
            else:
                self.memory[0x8000:0x8000 + len(rom)] = rom
            self.PC = 0x8000

    def fetch_byte(self):
        byte = self.read(self.PC)
        self.PC += 1
        return byte

    def read(self, addr):
        if addr < 0x2000:
            return self.memory[addr % 0x0800]
        elif 0x2000 <= addr < 0x4000:
            return self.ppu.read_register(addr % 8)
        elif addr == 0x4016:
            return self.controller.read()
        elif addr >= 0x8000:
            return self.memory[addr]
        return 0

    def write(self, addr, value):
        if addr < 0x2000:
            self.memory[addr % 0x0800] = value
        elif 0x2000 <= addr < 0x4000:
            self.ppu.write_register(addr % 8, value)
        elif addr == 0x4016:
            self.controller.write(value)

    def step(self):
        opcode = self.fetch_byte()
        if opcode in self.opcode_table:
            self.opcode_table[opcode]()

    def lda_immediate(self):
        self.A = self.fetch_byte()

    def lda_zero_page(self):
        addr = self.fetch_byte()
        self.A = self.read(addr)

    def sta_absolute(self):
        low = self.fetch_byte()
        high = self.fetch_byte()
        addr = (high << 8) | low
        self.write(addr, self.A)

    def jmp_absolute(self):
        low = self.fetch_byte()
        high = self.fetch_byte()
        self.PC = (high << 8) | low

    def get_framebuffer(self):
        return self.ppu.render_frame()