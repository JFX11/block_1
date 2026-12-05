"""Модуль для подсчета сводки по категориям"""


def check_argument(expense) -> str:
    """Возвращает строку результата проверки аргумента

    Args:
        expense - покупка

    Returns:
        Строка результат проверки
    """
    if type(expense) is not dict:
        return f"\nДАННЫЕ НЕ ДОБАВЛЕНЫ: '{expense}'\nНевалидный аргумент\n"

    if expense.get("category") is None or expense.get("amount") is None:
        return (
            f"\nДАННЫЕ НЕ ДОБАВЛЕНЫ: '{expense}'\nОтсутствует обязательный аргумент\n"
        )

    if expense.get("category") == "":
        return (
            f"\nДАННЫЕ НЕ ДОБАВЛЕНЫ: '{expense}'\nПустое значение ключа: 'category'\n"
        )

    if expense.get("amount") == "":
        return f"\nДАННЫЕ НЕ ДОБАВЛЕНЫ: '{expense}'\nПустое значение ключа: 'amount'\n"

    if type(expense.get("amount")) is not int:
        return f"\nДАННЫЕ НЕ ДОБАВЛЕНЫ: '{expense}'\nНевалидная цена товара\n"

    if expense["amount"] < 0:
        return f"\nДАННЫЕ НЕ ДОБАВЛЕНЫ: '{expense}'\nЦена не может быть отрицательной\n"

    return "OK"


def summarize(expenses) -> list:
    """Возвращает список сводки по категориям

    Args:
        expenses - список покупок

    Returns
        Итоговый список сводки по категориям
    """

    if type(expenses) is not list:
        raise TypeError("Аргумент не является списком")

    SUMMARY_BY_CATEGORY = []

    for expense in expenses:
        flag = True
        result_check_argument = check_argument(expense)

        if result_check_argument == "OK":
            for element in SUMMARY_BY_CATEGORY:
                if expense["category"] == element["category"]:
                    element["total"] = element["total"] + expense["amount"]
                    element["count"] += 1
                    flag = False
                    break

            if flag:
                SUMMARY_BY_CATEGORY.append(
                    {
                        "category": expense["category"],
                        "total": expense["amount"],
                        "count": 1,
                    }
                )
        else:
            print(result_check_argument)

    sorted_category = sorted(
        SUMMARY_BY_CATEGORY, key=lambda total: total["total"], reverse=True
    )

    return sorted_category


def format_total(kopecks) -> str:
    """Перевод копеек в формат PP.KK

    Args:
        kopecks = копейки в формате int

    Returns:
        строку в формате "PP.KK"
    """
    if type(kopecks) is not int:
        raise TypeError("Невалидные данные")

    if kopecks < 0:
        raise ValueError("Аргумент не может быть отрицательным числом")

    pp = kopecks // 100
    kk = kopecks % 100

    return f"{pp}.{kk:02d}"


def write_report(summary, filename) -> str:
    """Функция для записи результат в файл

    Args:
        summary - результат функции summarize или список
        filename - имя файла

    Returns:
        Строку результата записи данных в файл
    """
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for element in summary:
                expense = f"{element['category']} - {format_total(element['total'])} ({element['count']})"
                file.write(f"{expense}\n")

            return f"\nДанные добавлены в {filename}"
    except OSError:
        return f"\nОшибка записи в файл {filename}, повторите попытку"


if __name__ == "__main__":
    data = [
        {"category": "Еда", "amount": 15050},
        {"category": "Транспорт", "amount": 5000},
        {"category": "Еда", "amount": 20000},
        {"category": "Еда", "amount": 500},
        "мусор",
        {"category": "Транспорт", "amount": -100},
        {"amount": 100},
    ]

    print(summarize(data))
    print(summarize([]))
    print(summarize(data))


"""Описание работы модуля

Главная функция принимает список:
Если аргумент не явялется списком, падает исключение
TypeError("Аргумент не является списком"). 
Если передается список, то запускается цикл, для перебора всех элементов.

Каждый аргумент проверяется функцией check_argument(), 
Если аргумент невалидный, программа не завершается, а отображает в консоли пользователя
текст:
ДАННЫЕ НЕ ДОБАВЛЕНЫ: 'мусор'
Невалидный аргуме

ДАННЫЕ НЕ ДОБАВЛЕНЫ: '{'category': 'Транспорт', 'amount': -100}'
Цена не может быть отрицательной

ДАННЫЕ НЕ ДОБАВЛЕНЫ: '{'amount': 100}'
Отсутствует обязательный аргумент

Если аргумент валидный, возвращает строку "OK"

Затем происходит цикл по результирующему локальному списку SUMMARY_BY_CATEGORY, и валидные элементы
туда записываются

После этого, можно воспользоваться функцией write_report() - для записи данных из
SUMMARY_BY_CATEGORY в файл
Файлы записываются в формате "category - total, (count)"
Причем для записи total, вызывается функция format_total(), которая возвращает копейки
типа int в формат Рубли и копейки(PP.KK)


"""

# Тест-кейсы

# summarize(data) → [{"category":"Еда","total":35550,"count":3},
#                    {"category":"Транспорт","total":5000,"count":1}]
# summarize(5)   → TypeError
# summarize([])  → []
# write_report(...) → файл:
#   Еда — 355.50 (3)
#   Транспорт — 50.00 (1)
