from Entity import Entity, Player
from Map import Map
import random


def battle(player: Player, enemy):
    while True:
        print("     " + player.symbol + "\n \n     " + enemy.symbol)
        print("Player Health: " + str(player.health) + ", " + enemy.name + " Health: " + str(enemy.health))
        print("1. Attack")
        print("2. Spells")
        print("Q. Quit") # test
        command = input("> ").strip().lower()
        
        # player turn
        if command == "1":
            enemy.health -= player.base_damage
            print(f"You attack the {enemy.name} for {player.base_damage} damage!")

        if command == "2":
            print("Available spells:")
            for i, spell in enumerate(player.spells, start=1):
                print(f"{i}. {spell.name} - {spell.damage} {spell.damage_type} damage")
            spell_choice = input("Choose a spell: ").strip()
            if spell_choice.isdigit() and 1 <= int(spell_choice) <= len(player.spells):
                selected_spell = player.spells[int(spell_choice) - 1]
                enemy.health -= selected_spell.damage
                print(f"You cast {selected_spell.name} on the {enemy.name} for {selected_spell.damage} {selected_spell.damage_type} damage!")
            else:
                print("Invalid spell choice")
                continue
        if enemy.health <= 0:
            print(f"You have defeated the {enemy.name}!")
            return True

        # enemy turn
        if enemy.health < enemy.max_health/2:
            action_choice = random.randint(1, 2)
            if action_choice == 1:
                enemy.health += round(enemy.max_health * 0.3, 0)
                print(f"The {enemy.name} heals for {round(enemy.max_health * 0.3, 0)} health!")
                continue

        attack_choice = random.randint(1, 2)
        if attack_choice == 1:
            player.health -= enemy.base_damage
            print(f"The {enemy.name} attacks you for {enemy.base_damage} damage!")
        if attack_choice == 2 and enemy.spells:
            selected_spell = random.choice(enemy.spells)
            player.health -= selected_spell.damage
            print(f"The {enemy.name} casts {selected_spell.name} on you for {selected_spell.damage} {selected_spell.damage_type} damage!")    

        if player.health <= 0:
            print("Defeat")
            return False

        if command == "q":
            break
# battle tester
def test_battle(entity1: Entity, entity2: Entity, simulations: int):
    entity1_wins = 0
    entity2_wins = 0

    for _ in range(simulations):
        entity1.health = entity1.max_health
        entity2.health = entity2.max_health
        while True:
            entity1_action = random.randint(1, 3)
            entity2_action = random.randint(1, 3)
            heal = random.randint(0, 1)

            if entity1_action == 1:
                entity2.health -= entity1.base_damage
            elif entity1_action == 2 and entity1.spells:
                entity2.health -= random.choice(entity1.spells).damage
            elif entity1_action == 3 and entity1.health < entity1.max_health/2 and heal == 1:
                entity1.health += round(entity1.max_health * 0.3, 0)

            if entity2_action == 1:
                entity1.health -= entity2.base_damage
            elif entity2_action == 2 and entity2.spells:
                entity1.health -= random.choice(entity2.spells).damage
            elif entity2_action == 3 and entity2.health < entity2.max_health/2 and heal == 1:
                entity2.health += round(entity2.max_health * 0.3, 0)

            if entity1.health <= 0:
                entity2_wins += 1
                break
            elif entity2.health <= 0:
                entity1_wins += 1
                break
        
    print(f"After {simulations} simulations:")
    print(f"{entity1.name} wins: {entity1_wins}")
    print(f"{entity2.name} wins: {entity2_wins}")
    entity1.health = entity1.max_health
    entity2.health = entity2.max_health


