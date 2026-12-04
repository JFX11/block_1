from datetime import datetime

expenses = []


def update_price(old_price, new_price):
    price = f"{(old_price + new_price) // 100}.{(old_price + new_price) % 100}"
    return float(price)


def convertation_price(price):
    if type(price) is int:
        return int(price) * 100

    elif type(price) is float:
        price = str(price)
        rub_and_kopeck = price.split(".")
        kopeck = rub_and_kopeck[1]

        if len(kopeck) == 1:
            rub_and_kopeck[1] = kopeck.ljust(2, "0")

        elif len(kopeck) > 2:
            kopeck = int(int(kopeck) / 10)
            rub_and_kopeck[1] = str(kopeck)

        return int(rub_and_kopeck[0] + rub_and_kopeck[1])


def check_price(price):
    if price.isalnum():
        return int(price)
    elif price.replace(".", "").isalnum():
        return float(price)


def check_arguments(name, price):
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
                "price": check_price(price),
                "date": str(datetime.date(datetime.now())),
            }
        )

    elif expenses:
        for expenditure in expenses:
            if expenditure["name"] == name:
                expenditure["price"] = update_price(
                    convertation_price(expenditure["price"]),
                    convertation_price(check_price(price)),
                )
                flag = True

        if not flag:
            expenses.append(
                {
                    "name": name,
                    "price": check_price(price),
                    "date": str(datetime.date(datetime.now())),
                }
            )


def list_expenses():
    return expenses


if __name__ == "__main__":
    print(update_price(15000, 5))

    print(
        "\nДля добавления расходов введите: add.\n Для отображения покупок введите: list\n Для выхода из программы введите: exit\n\n"
    )

    while n := input("\nВведите команду: "):
        match n.lower():
            case "add":
                try:
                    add(
                        name := input("Введите имя товара: "),
                        price := input("Введите затраченую сумму: "),
                    )

                    print("\nДанные успешно добавлены!!!")

                except ValueError:
                    print("\nНекорректные данные, повторите попытку\n")

            case "list":
                print(list_expenses())

            case "exit":
                print("\nПрограмма завершена")
                break
