from abc import ABC, abstractmethod

class Bank(ABC):
    def __init__(self, bank_id, name, num_of_employees, amount_of_revenue, amount_of_expenses, customers: list):
        self.bank_id = bank_id
        self.name = name
        self.num_of_employees = num_of_employees
        self.amount_of_revenue = amount_of_revenue
        self.amount_of_expenses = amount_of_expenses
        self.customers = customers

    def increase_revenue(self, revenue_to_add):
        self.amount_of_revenue = self.amount_of_revenue + revenue_to_add
        return self.amount_of_revenue

    def increase_expenses(self, expenses):
        self.amount_of_expenses = self.amount_of_expenses + expenses
        return self.amount_of_expenses


    def take_payment(self, customer, payment):
        if customer not in self.customers:
            print("customer not in bank")
        else:
            customer.amount_of_money -= payment
            self.increase_revenue(payment)


    @abstractmethod
    def calculate_customer_money(self):
        pass