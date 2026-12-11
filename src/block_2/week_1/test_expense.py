import expense


def check_class():
    expense_1 = expense.Expense("car", 1500000, "2026-12-10")
    expense_2 = expense.Expense("ring", 115000, "2026-12-9")
    assert expense_1.name == "car"
    assert expense_1.amount == 1500000
    assert expense_1.date == "2026-12-10"

    assert expense_2.name == "ring"
    assert expense_2.amount == 115000
    assert expense_2.date == "2026-12-9"

    expense_1.name = "pc"
    expense_1.amount += 380000
    expense_1.date = "2026-12-11"

    assert expense_1.name == "pc"
    assert expense_1.amount == 1880000
    assert expense_1.date == "2026-12-11"

    assert expense_2.name == "ring"
    assert expense_2.amount == 115000
    assert expense_2.date == "2026-12-9"

    print("OK")


if __name__ == "__main__":
    
