from bank import Bank
from hw_22_06.companycustomer import CompanyCustomer
from customer import Customer

class Discount(Bank):
    def __init__(self, bank_id, name, num_of_employees, amount_of_revenue, amount_of_expenses, customers: list):
        super().__init__(bank_id, name, num_of_employees, amount_of_revenue, amount_of_expenses, customers)

    def calculate_customer_money(self):
        total = 0
        for customer in self.customers:
            total += customer.amount_of_money

        self.amount_of_revenue = total
        return self.amount_of_revenue


