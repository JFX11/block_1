import json
import sys
from datetime import datetime

EXPENSES = []


def to_kopecks(price) -> int:
    if not price:
        raise ValueError("Некорректный формат")
    if price[0] == ".":
        price = "0" + price
    price = price.strip().replace(",", ".")
    try:
        if price.isdigit():
            return int(price) * 100

        else:
            price = str(round(float(price), 2))
            rub, kop = price.split(".")
            if kop == "":
                return int(rub) * 100
            elif len(kop) == 1:
                kop = kop.ljust(2, "0")
                return (int(rub) * 100) + int(kop)
            elif len(kop) == 2:
                return (int(rub) * 100) + int(kop)
            else:
                return (int(rub) * 100) + int(kop[:2])
    except ValueError:
        raise ValueError("Некорректный формат")


def add_kopecks(a, b) -> int:
    return a + b


def format_kopecks(kopecks) -> str:
    if kopecks < 0:
        raise ValueError("Цена должна быть положительным числом")

    return f"{kopecks // 100}.{kopecks % 100:02d}"


def check_arguments(name, price):
    if not name or not price:
        raise ValueError("Неккоректные данные")
    if type(name) is not str:
        raise ValueError("Некорректное имя")
    if not price.replace(".", "").replace(",", "").isdigit():
        raise ValueError("Стоимость должна быть целым положительным числом")
    if name in ("name", "price", "date") or price in ("name", "price", "date"):
        raise ValueError("Неккоректные данные для записи.")


def add(name, price):

    EXPENSES.append(
        {
            "name": name,
            "price": to_kopecks(price),
            "date": str(datetime.date(datetime.now())),
        }
    )

    with open("expenses_json", "w", encoding="utf-8") as f:
        json.dump(EXPENSES, f, ensure_ascii=False, indent=2)


def edit():
    dt = {}
    for i, buy in enumerate(EXPENSES, start=1):
        print(f"{i}) {buy['name']}, {format_kopecks(buy['price'])}, {buy['date']}")
        dt[str(i)] = (buy["name"], buy["price"], buy["date"])
        counter = i

    n = input("Введите номер покупки для изменения(Для отмены введите 0): ")

    if n != "0" and n <= str(counter):
        massage = "Выберите, что именно вы хотите изменить(Для выхода введите 0)\n 1) name\n2) price\n3) name, price\n\n"
        print(massage)
        while edit_arg := input():
            match edit_arg:
                case "1":
                    new_name = input("\nВведите новое имя: ")
                    check_arguments(new_name, "100")
                    EXPENSES[int(n) - 1]["name"] = new_name
                    print("Имя обновлено")
                case "2":
                    new_price = input("\nВведите новую сумму: ")
                    check_arguments("mock", new_price)
                    EXPENSES[int(n) - 1]["price"] = to_kopecks(new_price)
                    print("Цена обновленна")
                case "3":
                    new_name = input("\nВведите новое имя: ")
                    new_price = input("\nВведите новую сумму: ")
                    check_arguments(new_name, new_price)
                    EXPENSES[int(n) - 1]["name"], EXPENSES[int(n)-1]["price"] = (
                        new_name,
                        to_kopecks(new_price),
                    )
                    print("Параметры обнолены")
                case "0":
                    break
                case _:
                    print(massage)
                    continue

        with open("expenses_json", "w", encoding="utf-8") as f:
            json.dump(EXPENSES, f, ensure_ascii=False, indent=2)
    else:
        print("Изменение отменено")
        
        
def delete():
    dt = {}
    for i, buy in enumerate(EXPENSES, start=1):
        print(f"{i}) {buy['name']}, {format_kopecks(buy['price'])}, {buy['date']}")
        dt[str(i)] = (buy["name"], buy["price"], buy["date"])
        
    n = input("Выберите, какую покупку вы хотите удалить(Для выхода введите 0): ")
    
    del EXPENSES[int(n)-1]
    
    with open("expenses_json", "w", encoding="utf-8") as f:
        json.dump(EXPENSES, f, ensure_ascii=False, indent=2)


def list_expenses():
    for buy in EXPENSES:
        print(f"{buy['name']}, {format_kopecks(buy['price'])}, {buy['date']}")


if __name__ == "__main__":
    try:
        with open("expenses_json", "r", encoding="utf-8") as f:
            if f.read():
                f.seek(0)
                EXPENSES = json.load(f)
    except FileNotFoundError:
        print("json файл не найден. Создаю новый ...")
    except json.JSONDecodeError:
        print("\nОшибка чтения json, выполняю остановку программы ...\n")
        sys.exit(1)

    print(
        "\nДля добавления расходов введите: add.\n Для отображения покупок введите: list\n Для выхода из программы введите: exit\n\n"
    )

    while n := input("\nВведите команду: "):
        match n.lower():
            case "add":
                try:
                    name = input("Введите имя товара: ")
                    price = input("Введите затраченую сумму: ")
                    check_arguments(name, price)

                    add(name, price)

                    print("\nДанные успешно добавлены!!!")

                except ValueError:
                    print("\nНекорректные данные, повторите попытку\n")
            case "edit":
                edit()
            case "list":
                list_expenses()

            case "exit":
                print("\nПрограмма завершена")
                break

            case _:
                print("\nПовторите попытку!!!")
