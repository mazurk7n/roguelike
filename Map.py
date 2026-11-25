
class Map:
    def __init__(self, width, height, map_file):
        self.width = width
        self.height = height
        self.tiles = [
            [
                map_file[y][x] for x in range(width)
            ]
            for y in range(height)
        ]
        self.entities = []

    def is_walkable(self, x: int, y: int):
        return (
            0 <= x < self.width
            and 0 <= y < self.height
            and self.tiles[y][x] == "."
        )

    def can_move(self, entity, x: int, y: int):
        if not self.is_walkable(x, y):
            return False

        for other in self.entities:
            if other is not entity and other.x == x and other.y == y:
                if not other.walkable:
                    return False

        return True

    def add_entity(self, entity):
        if not self.can_move(entity, entity.x, entity.y):
            return False

        self.entities.append(entity)
        return True

    def remove_entity(self, entity):
        if entity in self.entities:
            self.entities.remove(entity)
            return True
        return False

    def adjacent_entities(self, entity):
        return [
            other
            for other in self.entities
            if other is not entity
            and abs(other.x - entity.x) + abs(other.y - entity.y) == 1
        ]

    def render(self):
        display = [row.copy() for row in self.tiles]

        for entity in self.entities:
            display[entity.y][entity.x] = entity.symbol

        return "\n".join("".join(row) for row in display)