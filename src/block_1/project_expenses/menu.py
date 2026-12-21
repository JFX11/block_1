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
            if int(price) != 0:
                return int(price) * 100

        else:
            price = str(round(float(price), 2))
            rub, kop = price.split(".")
            if kop == "":
                res_1 = int(rub) * 100
                if res_1 > 0:
                    return res_1
            elif len(kop) == 1:
                kop = kop.ljust(2, "0")
                res_2 = (int(rub) * 100) + int(kop)
                if res_2 > 0:
                    return res_2
            elif len(kop) == 2:
                res_3 = (int(rub) * 100) + int(kop)
                if res_3 > 0:
                    return res_3
            else:
                res_4 = (int(rub) * 100) + int(kop[:2])
                if res_4 > 0:
                    return res_4

        raise ValueError("Сумма должна быть больше 0")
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
    if price in ("name", "price", "date"):
        raise ValueError("Введите число")


def is_valid_date(date, fmt="%Y-%m-%d"):
    return datetime.strptime(date, fmt).strftime("%Y-%m-%d")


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
        while True:
            try:
                dt = {}
                for i, buy in enumerate(EXPENSES, start=1):
                    print(
                        f"{i}) {buy['name']}, {format_kopecks(buy['price'])}, {buy['date']}"
                    )
                    dt[str(i)] = (buy["name"], buy["price"], buy["date"])

                n = int(
                    input(
                        "\nВведите номер покупки для изменения(Для отмены введите 0): \n"
                    )
                )
            except ValueError:
                print("Ошибка. Повторите попытку")
            else:
                if n != 0 and 0 <= int(n) <= len(dt):
                    while True:
                        try:
                            n_1 = int(
                                input(
                                    "Выберите, что именно вы хотите изменить(Для выхода введите 0)\n1) name\n2) price\n3) name, price\n"
                                )
                            )
                        except ValueError:
                            print("Ошибка. Повторите попытку")
                            continue
                        else:
                            match n_1:
                                case 1:
                                    while True:
                                        try:
                                            new_name = input("\nВведите новое имя: ")
                                            check_arguments_name(new_name)
                                            EXPENSES[int(n) - 1]["name"] = new_name
                                            print("\nИмя обновлено")
                                            write_file()
                                            break
                                        except ValueError:
                                            print(
                                                "Некорректное имя. Попроубуйте еще раз."
                                            )
                                            continue

                                case 2:
                                    while True:
                                        try:
                                            new_price = input("\nВведите новую сумму: ")
                                            check_arguments_price(new_price)
                                            EXPENSES[int(n) - 1]["price"] = to_kopecks(
                                                new_price
                                            )
                                            print("\nЦена обновленна")
                                            write_file()
                                            break
                                        except ValueError:
                                            print(
                                                "Некорректная сумма. Попробуйте еще раз"
                                            )
                                            continue
                                case 3:
                                    while True:
                                        try:
                                            new_name = input("\nВведите новое имя: ")
                                            new_price = input("\nВведите новую сумму: ")
                                            check_arguments_name(new_name)
                                            check_arguments_price(new_price)
                                            (
                                                EXPENSES[int(n) - 1]["name"],
                                                EXPENSES[int(n) - 1]["price"],
                                            ) = (
                                                new_name,
                                                to_kopecks(new_price),
                                            )
                                            print("\nПараметры обновлены")
                                            write_file()
                                            break
                                        except ValueError:
                                            print(
                                                "Некорректные аргументы. Попробуйте еще раз.\n"
                                            )
                                            continue
                                case 0:
                                    print(
                                        "Выход из режима выбора параметров для изменения"
                                    )
                                    break
                                case _:
                                    print("\nОшибка. Повторите пожалуйста")
                                    continue

                elif n == 0:
                    print("Выход из режима редактирования")
                    break

                else:
                    print("Ошибка выбора покупки. Выберите товар из списка")
                    continue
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


def search_date():
    flag = True
    while flag:
        try:
            date = is_valid_date(input("Введите дату в формате YYYY-MM-DD: "))

        except ValueError:
            print("\nОшибка формата даты.\n")
            continue
        else:
            if EXPENSES:
                filt = [x for x in EXPENSES if x["date"] == date]
                if filt:
                    for n in filt:
                        print(f"{n['name']}, {format_kopecks(n['price'])}, {n['date']}")
                else:
                    print("По данной дате покупок нет")
            else:
                print("Список покупок пуст")

            flag = False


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
    print("Для вывода покупок за дату, введите: filter")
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
                search_date()
            case "list":
                list_expenses()

            case "exit":
                print("\nПрограмма завершена")
                break

            case _:
                print("\nПовторите попытку!!!")
