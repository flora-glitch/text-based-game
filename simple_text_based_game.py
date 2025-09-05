# simple text based game

import random

class Player:
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.attack = 10

    def take_damage(self, damage):
        self.health -= damage
        if self.health <= 0:
            print("You died!")
            return False
        return True

    def attack_enemy(self, enemy):
        damage = random.randint(5, self.attack)
        enemy.health -= damage
        print(f"You attack for {damage} damage.")

class Enemy:
    def __init__(self, name, health, attack):
        self.name = name
        self.health = health
        self.attack = attack

    def attack_player(self, player):
        damage = random.randint(5, self.attack)
        player.take_damage(damage)
        print(f"{self.name} attacks for {damage} damage.")

def fight(player, enemy):
    """Fight sequence."""
    while player.health > 0 and enemy.health > 0:
        input("Press enter to attack.")
        player.attack_enemy(enemy)
        if enemy.health <= 0:
            print(f"You defeated {enemy.name}!")
            return True
        enemy.attack_player(player)
    return False

def main():
    """Main game."""
    name = input("Enter your name: ")
    player = Player(name)
    enemy = Enemy("Goliath", 50, 8)
    print(f"Welcome {name}! A {enemy.name} appears.")
    if fight(player, enemy):
        print("You win!")
    else:
        print("Game over.")

if __name__ == "__main__":
    main()