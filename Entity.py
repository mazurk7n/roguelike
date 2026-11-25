import random


class Entity:
    def __init__(
        self,
        x: int,
        y: int,
        symbol: str,
        walkable: bool = False,
        interactable: bool = False,
    ):
        self.x = x
        self.y = y
        self.symbol = symbol
        self.walkable = walkable
        self.interactable = interactable

    def move(self, dx: int, dy: int, game_map):
        new_x = self.x + dx
        new_y = self.y + dy

        if not game_map.can_move(self, new_x, new_y):
            return False

        self.x = new_x
        self.y = new_y
        return True

    def interact(self, other):
        return " "


class Player(Entity):
    def __init__(self, x: int, y: int):
        super().__init__(x, y, "@")


class Enemy(Entity):
    def __init__(self, x: int, y: int):
        super().__init__(x, y, "Y", interactable=True)

    def interact(self, other):
        return " "

    def take_turn(self, game_map):
        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]
        random.shuffle(directions)

        for dx, dy in directions:
            if self.move(dx, dy, game_map):
                break
