import test_expense


class Expense:
    def __init__(self, name: str, amount: int, date: str):
        self.name = name
        self.amount = amount
        self.date = date


test_expense.check_class()
