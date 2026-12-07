import random


class Spell:
    def __init__(self, name: str, damage: int, damage_type: str):
        self.name = name
        self.damage = damage
        self.damage_type = damage_type

SPELLS = {
    "fireball": Spell("Fireball", 5 + random.randint(1, 5), "fire"),
    "ice_shard": Spell("Ice Shard", 5 + random.randint(1, 5), "ice")
}