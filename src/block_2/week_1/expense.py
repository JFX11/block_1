from datetime import datetime


class Expense:
    def __init__(self, name: str, amount: int):
        self.name = name
        self.amount = amount
        self.date = str(datetime.date(datetime.now()))
