from datetime import datetime

expenses = []


def update_price(old_price, new_price) -> str:
    result = f"{(old_price + new_price) // 100}.{(old_price + new_price) % 100}"
    return result
    
    
def convertation_price(price):
    if price.isalnum():
        return int(price) * 100
    elif price.replace(".", "").isalnum():
        return int(price.replace(".", "")) * 10


def add(name, price):
    if type(name) is not str:
        raise ValueError("Некорректное имя")
    if not price.replace(".", "").isalnum():
        raise ValueError("Стоимость должна быть целым положительным числом")
    if name in ("name", "price", "date") or price in ("name", "price", "date"):
        raise ValueError("Неккоректные данные для записи.")

    if not expenses:
        expenses.append(
            {"name": name, "price": price, "date": str(datetime.date(datetime.now()))}
        )
    else:
        for expenditure in expenses:
            if expenditure["name"] == name:
                # old_price = expenditure.get("price")
                # new_price = int(old_price.replace(".", "")) + pri
                expenditure["price"] = update_price(convertation_price((expenditure.get("price"))), convertation_price(price))
            else:
                expenses.append(
                    {
                        "name": name,
                        "price": price,
                        "date": str(datetime.date(datetime.now())),
                    }
                )
                break


def list_expenses():
    return expenses


if __name__ == "__main__":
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
                print("Программа завершена\n")
                break
