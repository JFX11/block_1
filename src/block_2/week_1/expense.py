from test_expense import check_class

class Expense:
    def __init__(self, name: str, amount: int, date: str):
        self.name = name
        self.amount = amount
        self.date = date


if __name__ == "__main__":
    
    check_class(expense_1 = Expense("car", 1500000, "2026-12-10"), expense_2 = Expense("ring", 115000, "2026-12-9"))