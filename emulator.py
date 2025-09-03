
import pygame
import numpy as np
import threading
from cpu import CPU6502
from ppu import PPU
from controller import Controller
from config import key_bindings

def decode_chr(chr_data):
    """Decode CHR ROM into 256 tiles (8x8 pixels each)"""
    tiles = []
    for i in range(0, len(chr_data), 16):
        tile = np.zeros((8, 8), dtype=np.uint8)
        for row in range(8):
            plane0 = chr_data[i + row]
            plane1 = chr_data[i + row + 8]
            for col in range(8):
                bit0 = (plane0 >> (7 - col)) & 1
                bit1 = (plane1 >> (7 - col)) & 1
                tile[row][col] = (bit1 << 1) | bit0
        tiles.append(tile)
    return tiles

def render_frame(tiles, nametable, scroll_x):
    """Render a full 256x240 frame using tiles and a name table"""
    frame = np.zeros((256, 240, 3), dtype=np.uint8)
    palette = [
        (84, 84, 84),     # Color 0
        (0, 30, 116),     # Color 1
        (8, 16, 144),     # Color 2
        (48, 0, 136),     # Color 3
    ]

    for y in range(30):  # 30 rows
        for x in range(32):  # 32 columns
            tile_index = nametable[y][(x + scroll_x // 8) % 64]
            tile = tiles[tile_index % len(tiles)]
            for row in range(8):
                for col in range(8):
                    px = x * 8 + col - (scroll_x % 8)
                    py = y * 8 + row
                    if 0 <= px < 256 and 0 <= py < 240:
                        color = palette[tile[row][col]]
                        frame[px][py] = color
    return frame

def run_emulator(rom_path):
    # Load ROM
    with open(rom_path, "rb") as f:
        rom_data = f.read()

    # Parse iNES header
    if rom_data[0:4] != b"NES\x1a":
        raise ValueError("Invalid NES file format")

    prg_size = rom_data[4] * 16 * 1024
    chr_size = rom_data[5] * 8 * 1024
    trainer_size = 512 if rom_data[6] & 0b100 else 0

    header_size = 16
    prg_start = header_size + trainer_size
    chr_start = prg_start + prg_size

    chr_rom = rom_data[chr_start:chr_start + chr_size]
    tiles = decode_chr(chr_rom)

    # Dummy name table (30 rows × 64 columns)
    nametable = [[(x + y) % 256 for x in range(64)] for y in range(30)]

    # Initialize Pygame
    pygame.init()
    screen = pygame.display.set_mode((256, 240))
    pygame.display.set_caption("NES Mulator")

    clock = pygame.time.Clock()
    scroll_x = 0
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        scroll_x = (scroll_x + 1) % (64 * 8)
        frame = render_frame(tiles, nametable, scroll_x)
        pygame.surfarray.blit_array(screen, frame)
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()