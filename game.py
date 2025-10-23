

class simulation:

class grid:
    objects = []
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.grid = [[0 for _ in range(width)] for _ in range(height)]

    def get_cell(self, x, y):
        return self.grid[y][x]

    def set_cell(self, x, y, value):
        self.grid[y][x] = value
    def add_object(self, object):
        self.objects.append(object)
    def get_objects(self):
        return self.objects