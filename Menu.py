from Entity import Player, BasicDemon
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

        

