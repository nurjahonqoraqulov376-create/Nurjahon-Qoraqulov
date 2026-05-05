from datetime import datetime

class Expense:
    def __init__(self, title, amount):
        self.title = title
        self.amount = amount
        self.date = datetime.now()

    def info(self):
        return f"{self.title} - {self.amount} so'm ({self.date.strftime('%Y-%m-%d %H:%M')})"

class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self, title, amount):
        self.expenses.append(Expense(title, amount))

    def show_all(self):
        for exp in self.expenses:
            print(exp.info())

    def total(self):
        return sum(exp.amount for exp in self.expenses)

app = ExpenseTracker()
app.add_expense("Non", 5000)
app.add_expense("Transport", 3000)

app.show_all()
print("Umumiy:", app.total(), "so'm")