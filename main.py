import os

from Entity import BasicDemon, BerserkerDemon, Entity, Player
from Map import Map
from Menu import battle, test_battle

with open("map.txt", "r", encoding="utf-8") as file:
    map_file = [line.rstrip("\n\r") for line in file]



CONTROLS = {
    "w": (0, -1),
    "a": (-1, 0),
    "s": (0, 1),
    "d": (1, 0),
    "p": (0, 0),
}

ENEMIES = {
    "D": BasicDemon,
    "B": BerserkerDemon
    }


def main():
    game_map = Map(height=10, width=20, map_file=map_file)
    player = Player(1, 1)
    enemy = BasicDemon(1, 2)
    game_map.add_entity(player)
    game_map.add_entity(enemy)
    error_id = 0
    message = ""
    debug = False

    
    print("Move with W, A, S, D. Press E to interact or Q to quit.")
    test = 1
    test_entity = BasicDemon(2, 1)
    # game loop
    while True:
        # dead enemy removal
        for entity in game_map.entities[:]:
            if isinstance(entity, BasicDemon) and entity.health <= 0:
                game_map.remove_entity(entity)


        # test dodawania istoty
        # test += 1
        # if test == 3:
        #     game_map.add_entity(test_entity)
        # if test == 6:
        #     game_map.remove_entity(test_entity)
        #   os.system('cls' if os.name == 'nt' else 'clear') # clearing the terminal on every loop
        print(game_map.render())
        
        # Error handling
        if error_id != 0:
            if error_id == 1:
                print("")
                #print("Unknown command. Use W, A, S, D, E, or Q.")
            elif error_id == 2:
                print("You can't move there.")
            elif error_id == 3:
                print("Can't add entity there.")
        if message:
            print(message)

        error_id = 0
        message = ""
        
        command = input("> ").strip().lower()

        if debug:
            if command == ("back"):
                debug = False
                continue
            if command == ("add"):
                x = int(input("X: "))
                y = int(input("Y: "))
                symbol = input("Symbol: ")
                new_enemy = ENEMIES.get(symbol)(x, y)
                if not game_map.add_entity(new_enemy):
                    error_id = 3
                    continue
            if command == ("remove"):
                entity_name = input("Symbol: ")
                game_map.remove_entity(next((e for e in game_map.entities if e.symbol == entity_name), None))
            if command == ("list"):
                print("Entities: ")
                for entity in game_map.entities:
                    print(f"Symbol: {entity.symbol}, Position: ({entity.x}, {entity.y})")
            if command == ("battletest"):
                entity1_symbol = input("Entity 1 Symbol: ").strip().casefold()
                entity2_symbol = input("Entity 2 Symbol: ").strip().casefold()
                entity1 = next(
                    (e for e in game_map.entities if e.symbol.casefold() == entity1_symbol),
                    None,
                )
                entity2 = next(
                    (e for e in game_map.entities if e.symbol.casefold() == entity2_symbol),
                    None,
                )
                if entity1 is None or entity2 is None:
                    print("wrong data")
                    continue
                simulations = int(input("Number of simulations: "))
                test_battle(entity1, entity2, simulations)
                
        if command in ("q", "quit"):
            break

        if command == ("debug"):
            debug = True



        if command in ("e", "interact"):
            nearby_entities = game_map.adjacent_entities(player)
            target = next(
                (entity for entity in nearby_entities if entity.interactable),
                None,
            )
            if target is None:
                continue

            if not battle(player, target):
                print("Game Over")
                break
            
            message = target.interact(player)
            for entity in game_map.entities:
                if isinstance(entity, BasicDemon):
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
            if isinstance(entity, Entity) and entity is not player:
                entity.take_turn(game_map)

if __name__ == "__main__":
    main()