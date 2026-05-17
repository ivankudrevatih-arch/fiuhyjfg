import random


class Creature:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp
        self.max_hp = hp

    def is_alive(self):
        return self.hp > 0


class Player(Creature):
    def __init__(self, name, hp=100):
        super().__init__(name, hp)
        self.level = 1
        self.exp = 0
        self.potions = 3
        self.dmg_potions = 0
        self.dmg_buff = 0
        self.buff_turns = 0
        self.gold = 50
        self.crit_chance = 0.15
        self.skills = [
            {
                "name": "Швидкий удар",
                "min_dmg": 10,
                "max_dmg": 15,
                "chance": 0.9
            },
            {
                "name": "Потужний удар",
                "min_dmg": 25,
                "max_dmg": 40,
                "chance": 0.4
            },
            {
                "name": "Удар в серце",
                "min_dmg": 60,
                "max_dmg": 80,
                "chance": 0.15
            }
        ]

    def heal(self):
        if self.potions > 0:
            self.potions -= 1
            amount = 40 + (self.level * 5)
            self.hp += amount
            if self.hp > self.max_hp:
                self.hp = self.max_hp
            print(f"Ти вилікувався на {amount} HP")
            print(f"Твоє здоров'я: {self.hp}")
            print(f"Зіль залишилось: {self.potions}")
        else:
            print("У тебе немає зіль")

    def drink_dmg_potion(self):
        if self.dmg_potions > 0:
            self.dmg_potions -= 1
            self.dmg_buff = 10
            self.buff_turns = 3
            print(
                f"Ви випили зілля шкоди! Ваші атаки посилено на +{self.dmg_buff} на наступні {self.buff_turns} ходи(ів).")
        else:
            print("У тебе немає зіль шкоди!")

    def gain_exp(self, amount):
        self.exp += amount
        print(f"Ти отримав {amount} досвіду")
        if self.exp >= 100:
            self.new_level()

    def new_level(self):
        self.level += 1
        self.exp = 0
        self.max_hp += 20
        self.hp = self.max_hp
        print("\nНовий рівень")
        print(f"Рівень: {self.level}")
        print(f"Максимальне здоров'я: {self.max_hp}\n")


class Monster(Creature):
    def __init__(self, player_level):
        monster_types = [
            {"name": "Гоблін-злодій", "hp": (30, 50), "power": (8, 14)},
            {"name": "Орк-боксер", "hp": (60, 90), "power": (15, 25)},
            {"name": "Скелет-воїн", "hp": (40, 60), "power": (10, 18)},
            {"name": "Дикий вепр", "hp": (50, 70), "power": (12, 20)}
        ]
        chosen_type = random.choice(monster_types)
        name = chosen_type["name"]
        hp = random.randint(chosen_type["hp"][0], chosen_type["hp"][1]) + (player_level * 8)
        super().__init__(name, hp)
        self.power = random.randint(chosen_type["power"][0], chosen_type["power"][1]) + (player_level * 2)
        self.gold_reward = random.randint(10, 25) + (player_level * 5)


class Event:
    def __init__(self, name, description):
        self.name = name
        self.description = description

    def trigger(self, player):
        print("-" * 30)
        print(f"Подія: {self.name}. {self.description}")


class TrainerEvent(Event):
    def __init__(self):
        super().__init__('Тренер з фехтування', 'Ви зустріли тренера, що може навчити вас нового')
        self.skills = [
            {
                "name": "Гарантований удар",
                "min_dmg": 5,
                "max_dmg": 10,
                "chance": 1.0
            },
            {
                "name": "Удар з ноги",
                "min_dmg": 12,
                "max_dmg": 20,
                "chance": 0.7
            },
            {
                "name": "Смертельний випад",
                "min_dmg": 50,
                "max_dmg": 80,
                "chance": 0.15
            }
        ]

    def trigger(self, player):
        super().trigger(player)
        print('Навички на вибір:')
        for index, skill in enumerate(self.skills):
            print(
                f"  {index + 1}. {skill['name']} (Шкода: {skill['min_dmg']}-{skill['max_dmg']}, Шанс: {int(skill['chance'] * 100)}%)")

        try:
            choice = int(input("\nЯку навичку хочеш вивчити? (або 0 для виходу): "))
            if 1 <= choice <= len(self.skills):
                selected_skill = self.skills[choice - 1]
                if any(s['name'] == selected_skill['name'] for s in player.skills):
                    print("Ти вже знаєш цю навичку")
                else:
                    player.skills.append(selected_skill)
                    print(f"Ти вивчив нову навичку: {selected_skill['name']}")
            else:
                print("Ти пішов далі")
        except ValueError:
            print("Невірне введення")
        print("-" * 30)


class UpgradeEvent(Event):
    def __init__(self):
        super().__init__('Точильний камінь', 'Ви знайшли камінь, що допоможе покращить один з скілів')

    def trigger(self, player):
        super().trigger(player)
        print('Навички на вибір:')
        for index, skill in enumerate(player.skills):
            print(f"  {index + 1}. {skill['name']} ({skill['min_dmg']}-{skill['max_dmg']})")

        try:
            player_choice = int(input("Ваш вибір: "))
            if 1 <= player_choice <= len(player.skills):
                upgrade_skill = player.skills[player_choice - 1]
                upgrade_skill['min_dmg'] += 5
                upgrade_skill['max_dmg'] += 5
                print(
                    f"Навичку {upgrade_skill['name']} покращено! Нова шкода: {upgrade_skill['min_dmg']}-{upgrade_skill['max_dmg']}\n")
            else:
                print("Ви залишили навички без змін")
        except ValueError:
            print("Невірне введення")
        print("-" * 30)


class MerchantEvent(Event):
    def __init__(self):
        super().__init__('Мандрівний торговець', 'Ви зустріли купця, який не проти полегшити ваші кишені.')
        self.potion_price = 15
        self.dmg_potion_price = 25

    def trigger(self, player):
        super().trigger(player)
        while True:
            print(f"\nВаше золото: {player.gold}")
            print(f"  1. Купити зілля лікування (+40 HP) — {self.potion_price} золота (Маєте: {player.potions})")
            print(
                f"  2. Купити зілля шкоди (+10 до шкоди на 3 ходи) — {self.dmg_potion_price} золота (Маєте: {player.dmg_potions})")
            print("  3. Завершити покупки та піти далі")

            choice = input("\nЩо оберете? ")

            if choice == '1':
                if player.gold >= self.potion_price:
                    player.gold -= self.potion_price
                    player.potions += 1
                    print(f"Ви придбали зілля лікування! Тепер у вас {player.potions} шт.")
                else:
                    print("Торговець: 'У тебе недостатньо монет!'")
            elif choice == '2':
                if player.gold >= self.dmg_potion_price:
                    player.gold -= self.dmg_potion_price
                    player.dmg_potions += 1
                    print(f"Ви придбали зілля шкоди! Тепер у вас {player.dmg_potions} шт.")
                else:
                    print("Торговець: 'Це зілля коштує дорожче, підкопи грошей.'")
            elif choice == '3':
                print("Ви завершили покупки та вирушили в дорогу.")
                break
            else:
                print("Невірний вибір.")
        print("-" * 30)


print("Вітаємо у грі 'OOP Battles'")
player_name = input("Введіть ім'я героя: ")
player = Player(player_name)

print("\nПеред початком пригод ви заходите до місцевої лавки, щоб закупитися.")
initial_shop = MerchantEvent()
initial_shop.trigger(player)

print(f"{player.name} починає пригоду\n")

while player.is_alive():
    event_chance = random.random()
    if event_chance < 0.10:
        trainer = TrainerEvent()
        trainer.trigger(player)
        continue
    elif event_chance < 0.20:
        stone = UpgradeEvent()
        stone.trigger(player)
        continue
    elif event_chance < 0.35:
        merchant = MerchantEvent()
        merchant.trigger(player)
        continue

    enemy = Monster(player.level)
    print(f"\nПеред тобою: {enemy.name}")
    print(f"Здоров'я ворога: {enemy.hp}")
    print(f"Сила ворога: {enemy.power}")

    while enemy.is_alive() and player.is_alive():
        print(f"\nТвоє здоров'я: {player.hp} HP | Золото: {player.gold}")
        print("Що будеш робити?")

        for index, skill in enumerate(player.skills):
            print(
                f"  {index + 1}. {skill['name']} ({skill['min_dmg']}-{skill['max_dmg']} | Шанс: {int(skill['chance'] * 100)}%)")

        print(f"  {len(player.skills) + 1}. Полікуватись (Зілля: {player.potions})")
        print(f"  {len(player.skills) + 2}. Випити зілля шкоди (+10 dmg) (Залишилось: {player.dmg_potions})")
        print(f"  {len(player.skills) + 3}. Пропустити хід")

        try:
            player_choice = int(input("Ваш вибір: "))
        except ValueError:
            print("Потрібно ввести число")
            continue

        turn_taken = False

        if 1 <= player_choice <= len(player.skills):
            selected_skill = player.skills[player_choice - 1]
            print(f"\nТи використав {selected_skill['name']}")

            if random.random() <= selected_skill["chance"]:
                final_damage = random.randint(selected_skill["min_dmg"], selected_skill["max_dmg"])

                if player.buff_turns > 0:
                    final_damage += player.dmg_buff

                is_crit = random.random() <= player.crit_chance
                if is_crit:
                    final_damage *= 2
                    print("КРИТИЧНИЙ УДАР!")

                enemy.hp -= final_damage
                if enemy.hp < 0:
                    enemy.hp = 0
                print(f"Ти наніс {final_damage} шкоди")
                print(f"Здоров'я ворога: {enemy.hp}")
            else:
                print("Ти промахнувся")
            turn_taken = True

        elif player_choice == len(player.skills) + 1:
            player.heal()
            turn_taken = True

        elif player_choice == len(player.skills) + 2:
            player.drink_dmg_potion()
            turn_taken = True

        elif player_choice == len(player.skills) + 3:
            print("Ти пропустив хід")
            turn_taken = True

        else:
            print("Невірний вибір")
            continue

        if turn_taken:
            if player.buff_turns > 0:
                player.buff_turns -= 1
                if player.buff_turns == 0:
                    player.dmg_buff = 0
                    print("Дія зілля шкоди закінчилася.")

            if enemy.is_alive():
                enemy_damage = random.randint(max(1, enemy.power - 3), enemy.power + 3)
                player.hp -= enemy_damage
                if player.hp < 0:
                    player.hp = 0
                print(f"\n{enemy.name} атакує")
                print(f"Ти отримав {enemy_damage} шкоди")
                print(f"Твоє здоров'я: {player.hp}")

    if player.is_alive() and not enemy.is_alive():
        print(f"\nТи переміг монстра {enemy.name}!")
        gain_xp = random.randint(40, 70)
        player.gain_exp(gain_xp)
        player.gold += enemy.gold_reward
        print(f"Ви підібрали з трупа {enemy.gold_reward} золота")

        if random.random() < 0.20:
            player.potions += 1
            print("У кишенях ворога ви також знайшли одне лікувальне зілля!")

print('\nГру завершено')
print(f"{player.name} дійшов до {player.level} рівня")