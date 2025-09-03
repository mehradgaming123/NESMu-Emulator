key_bindings = {
    'Up': 'w',
    'Down': 's',
    'Left': 'a',
    'Right': 'd',
    'A': 'z',
    'B': 'x',
    'Select': 'rshift',
    'Start': 'return'
}

recent_roms = []

def add_to_recent(path):
    if path not in recent_roms:
        recent_roms.insert(0, path)
        recent_roms[:] = recent_roms[:5]