import random
import Attacks

class Entity:
    def __init__(
        self,
        x: int,
        y: int,
        symbol: str,
        health: int,
        base_damage: int,
        name: str,
        walkable: bool = False,
        interactable: bool = False,
    ):
        self.x = x
        self.y = y
        self.symbol = symbol
        self.health = health
        self.max_health = health
        self.base_damage = base_damage
        self.name = name
        self.walkable = walkable
        self.interactable = interactable

        self.spells = []

    def move(self, dx, dy, game_map):
        new_x = self.x + dx
        new_y = self.y + dy

        if not game_map.can_move(self, new_x, new_y):
            return False

        self.x = new_x
        self.y = new_y
        return True

    def interact(self, other):
        return " "

    def take_turn(self, game_map):
        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]
        random.shuffle(directions)

        for dx, dy in directions:
            if self.move(dx, dy, game_map):
                break


class Player(Entity):
    def __init__(self, x, y):
        super().__init__(x, y, "@", name="Player", health=20, base_damage=5)
        self.spells = [Attacks.SPELLS["fireball"], Attacks.SPELLS["ice_shard"]]

# Enemies

class BasicDemon(Entity):
    def __init__(self, x, y):
        super().__init__(x, y, "D", name="Basic Demon", interactable=True, health=10, base_damage=3)
        self.spells = [Attacks.SPELLS["fireball"]]

class BerserkerDemon(Entity):
    def __init__(self, x, y):
        super().__init__(x, y, "B", name="Berserker Demon", interactable=True, health=25, base_damage=7)

