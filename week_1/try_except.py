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


def to_kopecks(price):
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


def add_kopecks(a, b):
    return a + b


def format_kopecks(kopecks):
    if kopecks <= 99:
        return f"{0}.{kopecks:02d}"
    return f"{}"


s = ["150", "150.5", "150.50", "150.05", "0.05", "10", "150.", "150.555", "", "-5"]
print(f"{99:02d}")
print(f"{50:02d}")
print(f"{0:02d}")
