
import random

# Створюємо списки
inventory = []

loot = ["Меч", "Щит", "Зілля", "Ключ", "Факел"]

# Додаємо 4 випадкові предмети
for i in range(4):
    item = random.choice(loot)
    inventory.append(item)

print("Мій рюкзак:", inventory)

# Додаємо новий предмет
new_item = input("Який предмет додати в рюкзак? ")
inventory.append(new_item)

print("Рюкзак після додавання:", inventory)

# Видаляємо предмет
remove_item = input("Який предмет видалити з рюкзака? ")

if remove_item in inventory:
    inventory.remove(remove_item)
    print("Предмет видалено!")
else:
    print("Такого предмета немає в рюкзаку!")

print("Фінальний рюкзак:", inventory)
