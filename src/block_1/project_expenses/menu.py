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


def format_kopecks(kopecks) -> str:
    if kopecks < 0:
        raise ValueError("Цена должна быть положительным числом")

    return f"{kopecks // 100}.{kopecks % 100:02d}"


def check_arguments_name(name):
    if not name:
        raise ValueError("Неккоректное имя")
    if name.replace(" ", "") == "":
        raise ValueError("Неккоректное имя")
    if name in ("name", "price", "date"):
        raise ValueError("Нельзя использовать данное имя")


def check_arguments_price(price):
    if not price:
        raise ValueError("Неккоректная сумма")
    if not price.replace(".", "").replace(",", "").isdigit():
        raise ValueError("Стоимость должна быть целым положительным числом")
    if int(price) < 1:
        raise ValueError("Стоимость должна быть целым положительным числом")
    if price in ("name", "price", "date"):
        raise ValueError("Введите число")


def is_valid_date(date, fmt="%Y-%m-%d") -> bool:
    try:
        datetime.strptime(date, fmt)
        return True
    except ValueError:
        return False


def write_file():
    with open("expenses_json", "w", encoding="utf-8") as f:
        json.dump(EXPENSES, f, ensure_ascii=False, indent=2)


def add(name, price):

    EXPENSES.append(
        {
            "name": name,
            "price": to_kopecks(price),
            "date": str(datetime.date(datetime.now())),
        }
    )

    write_file()


def edit():
    if EXPENSES:
        dt = {}
        for i, buy in enumerate(EXPENSES, start=1):
            print(f"{i}) {buy['name']}, {format_kopecks(buy['price'])}, {buy['date']}")
            dt[str(i)] = (buy["name"], buy["price"], buy["date"])

        n = int(input("Введите номер покупки для изменения(Для отмены введите 0): "))

        if n != "0" and n <= len(dt):
            while edit_arg := input(
                "Выберите, что именно вы хотите изменить(Для выхода введите 0)\n1) name\n2) price\n3) name, price\n"
            ):
                match edit_arg:
                    case "1":
                        new_name = input("\nВведите новое имя: ")
                        check_arguments_name(new_name)
                        EXPENSES[int(n) - 1]["name"] = new_name
                        print("\nИмя обновлено")
                        break
                    case "2":
                        new_price = input("\nВведите новую сумму: ")
                        check_arguments_price(new_price)
                        EXPENSES[int(n) - 1]["price"] = to_kopecks(new_price)
                        print("\nЦена обновленна")
                        break
                    case "3":
                        new_name = input("\nВведите новое имя: ")
                        new_price = input("\nВведите новую сумму: ")
                        check_arguments_name(new_name)
                        check_arguments_price(new_price)
                        EXPENSES[int(n) - 1]["name"], EXPENSES[int(n) - 1]["price"] = (
                            new_name,
                            to_kopecks(new_price),
                        )
                        print("\nПараметры обновлены")
                        break
                    case "0":
                        break
                    case _:
                        print("\nОшибка. Повторите пожалуйста")
                        continue

            write_file()
        else:
            print("Изменение отменено")
    else:
        print("Список покупок пуст, изменять нечего")


def delete():
    if EXPENSES:
        dt = {}
        for i, buy in enumerate(EXPENSES, start=1):
            print(f"{i}) {buy['name']}, {format_kopecks(buy['price'])}, {buy['date']}")
            dt[str(i)] = (buy["name"], buy["price"], buy["date"])
        while n := input(
            "Выберите, какую покупку вы хотите удалить(Для выхода введите 0): "
        ):
            try:
                if n.isdigit() and (0 < int(n) <= len(dt)):
                    del EXPENSES[int(n) - 1]
                    write_file()
                    print("\nПокупка удалена\n")
                    break
                elif int(n) == 0:
                    break
                else:
                    print("\nОшибка удаления. Выберите покупку\n")
                    continue
            except ValueError:
                print("\nОшибка удаления. Выберите покупку\n")
                continue

    else:
        print("Список покупок пуст, изменять нечего")


def filter_date(date):
    if is_valid_date(date):
        if EXPENSES:
            filt = [x for x in EXPENSES if x["date"] == date]
            if filt:
                for n in filt:
                    print(f"{n['name']}, {format_kopecks(n['price'])}, {n['date']}")
            else:
                print("По данной дате покупок нет")
        else:
            print("Список покупок пуст")
    else:
        print("\nНеккоректная дата\n")


def list_expenses():
    if EXPENSES:
        for buy in EXPENSES:
            print(f"{buy['name']}, {format_kopecks(buy['price'])}, {buy['date']}")
    else:
        print("Список покупок пуст.")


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

    print("\nДля добавления расходов введите: add")
    print("Для отображения покупок введите: list")
    print("Для изменения покупки программы введите: edit")
    print("Для удаления покупки, введите: delete")
    print("Для вывода покупок зя дату, введите: filter")
    print("Для выхода из программы введите: exit\n")

    while n := input("\nВведите команду: "):
        match n.lower():
            case "add":
                try:
                    name = input("Введите имя товара: ")
                    price = input("Введите затраченую сумму: ")
                    check_arguments_name(name)
                    check_arguments_price(price)

                    add(name, price)

                    print("\nДанные успешно добавлены!!!")

                except ValueError:
                    print("\nНекорректные данные, повторите попытку\n")
            case "edit":
                edit()
            case "delete":
                delete()
            case "filter":
                date = input("Введите дату в формате YYYY-MM-DD: ")
                filter_date(date)
            case "list":
                list_expenses()

            case "exit":
                print("\nПрограмма завершена")
                break

            case _:
                print("\nПовторите попытку!!!")
