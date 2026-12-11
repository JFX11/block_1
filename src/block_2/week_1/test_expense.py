def check_class(expense_1, expense_2):
    assert expense_1.name == "car", "имя класса expense_1"
    assert expense_1.amount == 1500000, "сумма класса expense_1"
    assert expense_1.date == "2026-12-10", "дата покупки класса expense_1"

    assert expense_2.name == "ring", "имя класса expense_2"
    assert expense_2.amount == 115000, "сумма класса expense_2"
    assert expense_2.date == "2026-12-9", "дата покупки класса expense_2"

    expense_1.name = "pc"
    expense_1.amount += 380000
    expense_1.date = "2026-12-11"

    assert expense_1.name == "pc", "измененное имя класса expense_1"
    assert expense_1.amount == 1880000, "измененная сумма класса expense_1"
    assert expense_1.date == "2026-12-11", "обновленная дата покупки класса expense_1"

    assert expense_2.name == "ring", "не измененная имя класса expense_2"
    assert expense_2.amount == 115000, "не измененная сумма класса expense_2"
    assert expense_2.date == "2026-12-9", "не измененная дата покупки класса expense_2"

    return 1


if __name__ == "__main__":
    check_class()

