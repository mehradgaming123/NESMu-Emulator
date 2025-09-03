import numpy as np

class PPU:
    def __init__(self, chr_rom):
        self.chr_rom = chr_rom  # 8KB CHR ROM
        self.framebuffer = np.zeros((240, 256, 3), dtype=np.uint8)
        self.scroll_x = 0  # Horizontal scroll offset

        # Simplified palette (4 colors)
        self.palette = [
            [0, 0, 0],       # Transparent
            [255, 255, 255], # White
            [192, 0, 0],     # Red
            [0, 192, 0]      # Green
        ]

    def get_tile(self, index):
        tile = np.zeros((8, 8), dtype=np.uint8)
        base = index * 16
        for y in range(8):
            plane0 = self.chr_rom[base + y]
            plane1 = self.chr_rom[base + y + 8]
            for x in range(8):
                bit0 = (plane0 >> (7 - x)) & 1
                bit1 = (plane1 >> (7 - x)) & 1
                tile[y, x] = (bit1 << 1) | bit0
        return tile

    def draw_tile(self, tile, screen_x, screen_y, palette_index):
        for dy in range(8):
            for dx in range(8):
                color_id = tile[dy, dx]
                if color_id == 0:
                    continue
                color = self.palette[color_id]
                x = screen_x + dx
                y = screen_y + dy
                if 0 <= x < 256 and 0 <= y < 240:
                    self.framebuffer[y, x] = color

    def render_background(self, nametable):
        """
        Renders a scrolling background from a larger nametable.
        Nametable is a 2D array of tile indices (e.g., 30 rows × 64 columns).
        """
        for row in range(30):
            for col in range(33):  # One extra column for smooth scroll
                tile_x = (self.scroll_x // 8 + col) % len(nametable[0])
                tile_y = row
                tile_index = nametable[tile_y][tile_x]
                tile = self.get_tile(tile_index)
                screen_x = col * 8 - (self.scroll_x % 8)
                screen_y = row * 8
                self.draw_tile(tile, screen_x, screen_y, palette_index=1)

    def render_frame(self, nametable):
        self.framebuffer.fill(0)
        self.render_background(nametable)
        return self.framebuffer

    def scroll(self, dx):
        self.scroll_x += dx