from bank import Bank
from companycustomer import CompanyCustomer

class Hapoalim(Bank):
    def __init__(self, bank_id, name, num_of_employees, amount_of_revenue, amount_of_expenses, customers: list):
        for customer in customers:
            if isinstance(customer, CompanyCustomer):
                raise ValueError("Company customers are allowed only in Discount bank")
        super().__init__(bank_id, name, num_of_employees, amount_of_revenue, amount_of_expenses, customers)

    def calculate_customer_money(self):
        total = 0
        for customer in self.customers:
            total += customer.amount_of_money

        self.amount_of_revenue += total
        return self.amount_of_revenue