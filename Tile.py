class Tile:
    def __init__(self, name, symbol, walkable):
        self.name = name
        self.symbol = symbol
        self.walkable = walkable

wall = Tile("Wall", "#", False)
floor = Tile("Floor", ".", True)
door = Tile("Door", "+", True)

