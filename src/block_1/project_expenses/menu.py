from datetime import datetime

expenses = []


def to_kopecks(price) -> int:
    try:
        if price.isalnum():
            return int(price) * 100

        elif price.replace(".", "").isalnum():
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
        else:
            raise ValueError("Некорректный формат")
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
    if not price.replace(".", "").isalnum():
        raise ValueError("Стоимость должна быть целым положительным числом")
    if name in ("name", "price", "date") or price in ("name", "price", "date"):
        raise ValueError("Неккоректные данные для записи.")


def add(name, price):
    flag = False

    if not expenses:
        expenses.append(
            {
                "name": name,
                "price": to_kopecks(price),
                "date": str(datetime.date(datetime.now())),
            }
        )

    else:
        for expenditure in expenses:
            if expenditure["name"] == name:
                expenditure["price"] = add_kopecks(
                    expenditure["price"], to_kopecks(price)
                )
                flag = True

        if not flag:
            expenses.append(
                {
                    "name": name,
                    "price": to_kopecks(price),
                    "date": str(datetime.date(datetime.now())),
                }
            )


def list_expenses():
    for buy in expenses:
        print(f"\n{buy['name']}, {format_kopecks(buy['price'])}, {buy['date']}\n")

    return expenses


if __name__ == "__main__":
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

            case "list":
                list_expenses()

            case "exit":
                print("\nПрограмма завершена")
                break

            case _:
                print("\nПовторите попытку!!!")
