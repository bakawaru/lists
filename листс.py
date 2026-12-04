items = ["меч", "зелье", "ключ"]
print("Задание 1:", items)
print("Первый предмет:", items[0])
print("Второй предмет:", items[1])
print("Последний предмет:", items[-1])
inventory = []
inventory.append("меч")
print("После добавления меча:", inventory)
inventory.append("зелье")
print("После добавления зелья:", inventory)
inventory.append("ключ")
print("После добавления ключа:", inventory)
print("Количество предметов:", len(inventory))
if "ключ" in inventory:

    print("Дверь открыта!")
else:

    print("Нужен ключ.")
if "зелье" in inventory:
    inventory.remove("зелье")
print("Инвентарь после использования зелья:", inventory)
print("Твой инвентарь:")
for item in inventory:
    print("-", item)
item_to_remove = "щит"
if item_to_remove in inventory:

    inventory.remove(item_to_remove)

    print("Предмет «{item_to_remove}» удалён.")
else:

    print("Предмета «{item_to_remove}» нет в инвентаре.")
game_inventory = []
while True:
    command = input(

        "\nВведите команду «подобрать», «инвентарь» или «выход»: "
    ).lower()
    if command == "подобрать":

        item = input("Введите название предмета: ")

        game_inventory.append(item)

        print(f"Предмет «{item}» добавлен в инвентарь.")
    elif command == "инвентарь":
        print("Твой инвентарь:")
        if len(game_inventory) == 0:

            print("- Инвентарь пуст")
        else:

            for item in game_inventory:

                print("-", item)
    elif command == "выход":

        print("Игра завершена.")
        break
    else:

        print("Неизвестная команда.")

inventory.remove("щит")
