class object:
    def __init__(self, x, y, type):
        self.x = x
        self.y = y
        self.type = type
    def get_location(self):
        return (self.x, self.y)
    def get_type(self):
        return self.type

class miner(object):
    def __init__(self, x, y):
        super().__init__(x, y, "miner")
    def get_type(self):
        return "miner"
class iron_ore(object):
    def __init__(self, x, y):
        super().__init__(x, y, "iron_ore")
    def get_type(self):
        return "iron_ore"
class coal_ore(object):
    def __init__(self, x, y):
        super().__init__(x, y, "coal_ore")
    def get_type(self):
        return "coal_ore"