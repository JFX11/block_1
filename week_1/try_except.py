import string
from datetime import datetime


def validate_date(dict_item):
    try:
        valid_date = str(datetime.strptime(dict_item["date"], "%d.%m.%Y"))
        return valid_date[0:10]
    except ValueError:
        try:
            valid_date_1 = str(datetime.strptime(dict_item["date"], "%Y.%m.%d"))
            return valid_date_1[0:10]
        except ValueError:
            try:
                valid_date_2 = str(datetime.strptime(dict_item["date"], "%Y-%m-%d"))
                return valid_date_2[0:10]
            except ValueError:
                try:
                    valid_date_3 = str(datetime.strptime(dict_item["date"], "%d-%m-%Y"))
                    return valid_date_3[0:10]
                except ValueError:
                    try:
                        valid_date_4 = str(
                            datetime.strptime(dict_item["date"], "%d:%m:%Y")
                        )
                        return valid_date_4[0:10]
                    except ValueError:
                        try:
                            valid_date_5 = str(
                                datetime.strptime(dict_item["date"], "%d:%m:%Y")
                            )
                            return valid_date_5[0:10]
                        except ValueError:
                            return 0

expenses = []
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
                print('совпадение')
                break
        expenses.append(
            {
                "name": name,
                "price": price,
                "date": str(datetime.date(datetime.now())),
            }
        )


for 
