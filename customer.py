


class Customer:
    def __init__(self, customer_id, first_name, last_name, bank_name, credit_card_num, amount_of_money):
        self.customer_id = customer_id
        self.first_name = first_name
        self.last_name = last_name
        self.bank_name = bank_name
        self.credit_card_num = credit_card_num
        self.amount_of_money = amount_of_money

    def get_payment(self,amount):
        self.amount_of_money += amount
        return self.amount_of_money