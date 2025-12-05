import os
import time

class InvalidNameException(Exception):
    def __init__(self, *args):
        super().__init__(*args)

class NotEnoughGoldException(Exception):
    def __init__(self, *args):
        super().__init__(*args)

class WarriorDeadException(Exception):
    def __init__(self, *args):
        super().__init__(*args)


class Warrior:
    def __init__(self, nickname):
        self.nickname = nickname
        self.health = 100
        self.gold = 0

    def display_status(self):
        print(f"{self.nickname} - health: {self.health} - gold: {self.gold}")

    # ✔ Yeni əməliyyat 1 – qızıl çıxmaq (təhlükəsiz)
    def spend_gold(self, amount):
        if self.gold < amount:
            raise NotEnoughGoldException("Yeterince gold yoxdur.")
        self.gold -= amount

    # ✔ Yeni əməliyyat 2 – can artırmaq
    def heal(self, amount):
        self.health += amount
        if self.health > 100:
            self.health = 100

    def battle_monster(self):
        self.health -= 10
        if self.health <= 0:
            self.health = 0
            raise WarriorDeadException("Warrior öldü! Can 0 oldu.")
        self.gold += 1

    def store(self):
        print("[1] 1 gold 20 health")
        print("[2] 4 gold 100 health")
        try:
            choice = int(input("Enter choice: "))
        except ValueError:
            print("Yanlis secim")
            return

        try:
            if choice == 1:
                self.spend_gold(1)
                self.heal(20)
                print("Can +20 alındı (-1 gold)")

            elif choice == 2:
                self.spend_gold(4)
                self.health = 100
                print("Can 100 alındı (-4 gold)")

            else:
                print("Yanlis secim")

        except NotEnoughGoldException as e:
            print(e)



isPlay = True
isMenu = True

print("Welcome to Battle Monsters!")

while isPlay:
    time.sleep(1)
    nickname = input("Enter nickname for warrior: ")
    try:
        if not nickname.isalpha():
            raise InvalidNameException("Yanlis nickname. Minimum 1 herf olmalidir.")
        isMenu = True
    except InvalidNameException as e:
        print(e)
        isMenu = False
        time.sleep(2)
        os.system('cls')
        continue

    warrior = Warrior(nickname)

    while isMenu:
        print("[1] Display status")
        print("[2] Fight with Monsters")
        print("[3] Store")
        print("[4] Exit")

        try:
            choice = int(input("Enter choice: "))
        except ValueError:
            print("Yanlis secim")
            continue

        if choice == 1:
            warrior.display_status()

        elif choice == 2:
            try:
                warrior.battle_monster()
                print("Can -10, Gold +1")
            except WarriorDeadException as e:
                print(e)
                print("Oyun bitdi!")
                isPlay = False
                exit()

        elif choice == 3:
            warrior.store()

        elif choice == 4:
            isPlay = False
            exit()

        else:
            print("Sehv secim")

        time.sleep(3)
        os.system('cls')
