import os

from Entity import Player, Enemy
from Map import Map

with open("map.txt", "r", encoding="utf-8") as file:
    map_file = [line.rstrip("\n\r") for line in file]



CONTROLS = {
    "w": (0, -1),
    "a": (-1, 0),
    "s": (0, 1),
    "d": (1, 0),
}


def main() -> None:
    game_map = Map(height=10, width=20, map_file=map_file)
    player = Player(1, 1)
    enemy = Enemy(5, 5)
    game_map.add_entity(player)
    game_map.add_entity(enemy)
    error_id = 0
    message = ""

    
    print("Move with W, A, S, D. Press E to interact or Q to quit.")
    test = 1
    test_entity = Enemy(8, 8)
    # game loop
    while True:
        # test dodawania istoty
        test += 1
        if test == 3:
            game_map.add_entity(test_entity)
        if test == 6:
            game_map.remove_entity(test_entity)
        os.system('cls' if os.name == 'nt' else 'clear') # clearing the terminal on every loop
        print(game_map.render())
        
        # Error handling
        if error_id != 0:
            if error_id == 1:
                print("Unknown command. Use W, A, S, D, E, or Q.")
            elif error_id == 2:
                print("You can't move there.")
        if message:
            print(message)

        error_id = 0
        message = ""
        
        command = input("> ").strip().lower()

        if command in ("q", "quit"):
            print("Goodbye!")
            break

        if command in ("e", "interact"):
            nearby_entities = game_map.adjacent_entities(player)
            target = next(
                (entity for entity in nearby_entities if entity.interactable),
                None,
            )
            if target is None:
                message = " "
                continue

            message = target.interact(player)
            for entity in game_map.entities:
                if isinstance(entity, Enemy):
                    entity.take_turn(game_map)
            continue

        movement = CONTROLS.get(command)
        if movement is None:
            error_id = 1
            continue

        if not player.move(*movement, game_map):
            error_id = 2
            continue

        for entity in game_map.entities:
            if isinstance(entity, Enemy):
                entity.take_turn(game_map)

if __name__ == "__main__":
    main()