import pygame

class Controller:
    def __init__(self):
        self.state = [0] * 8  # NES has 8 buttons

    def update(self, keys, bindings):
        key_lookup = {
            'a': pygame.K_a,
            'b': pygame.K_b,
            'w': pygame.K_w,
            's': pygame.K_s,
            'd': pygame.K_d,
            'z': pygame.K_z,
            'x': pygame.K_x,
            'return': pygame.K_RETURN,
            'rshift': pygame.K_RSHIFT,
            'lshift': pygame.K_LSHIFT,
            'space': pygame.K_SPACE,
            'up': pygame.K_UP,
            'down': pygame.K_DOWN,
            'left': pygame.K_LEFT,
            'right': pygame.K_RIGHT,
        }

        key_map = ['A', 'B', 'Select', 'Start', 'Up', 'Down', 'Left', 'Right']
        for i, btn in enumerate(key_map):
            try:
                key_name = bindings[btn].lower()
                key_code = key_lookup[key_name]
                self.state[i] = 1 if keys[key_code] else 0
            except KeyError:
                print(f"[Warning] Key '{bindings.get(btn)}' not found in key_lookup.")
                self.state[i] = 0
            except Exception as e:
                print(f"[Error] Unexpected issue with button '{btn}': {e}")
                self.state[i] = 0