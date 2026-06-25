
from customer import Customer
from companycustomer import CompanyCustomer
from hapoalim import Hapoalim
from leomi import Leomi
from discount import Discount

if __name__ == '__main__':


    customer1 = Customer(1, "David", "Cohen", "Hapoalim", "1111-2222-3333-4444", 10000)
    customer2 = Customer(2, "Maya", "Levi", "Hapoalim", "2222-3333-4444-5555", 15000)
    customer3 = Customer(3, "Noam", "Israeli", "Leomi", "3333-4444-5555-6666", 8000)
    customer4 = Customer(4, "Yoni", "Mizrahi", "Leomi", "4444-5555-6666-7777", 12000)
    customer5 = Customer(5, "Tamar", "Avraham", "Leomi", "5555-6666-7777-8888", 9500)
    customer6 = Customer(6, "Lior", "Peretz", "Discount", "6666-7777-8888-9999", 18000)
    customer7 = Customer(7, "Shira", "Bar", "Discount", "7777-8888-9999-0000", 22000)
    customer8 = Customer(8, "Amit", "Shalom", "Hapoalim", "8888-9999-0000-1111", 11000)

    company_customer1 = CompanyCustomer(1, "Tech Solutions LTD", "Discount", 50000)
    company_customer2 = CompanyCustomer(2, "Green Energy LTD", "Discount", 75000)
    company_customer3 = CompanyCustomer(3, "Alpha Tech LTD", "Discount", 120000)


    hapoalim = Hapoalim(1, "hapoalim", 12, 12000,
                        14000, [customer1, customer2, customer8])

    leomi = Leomi(2, "leomi", 18, 45000,
                  27000, [customer4, customer3, customer5])

    discount = Discount(3, "Discount",25,  10000,
                        10000, [company_customer1, company_customer2, customer6, customer7])

    print("----- Calculate customer money -----")
    print("Hapoalim revenue:", hapoalim.calculate_customer_money())
    print("Leomi revenue:", leomi.calculate_customer_money())
    print("Discount revenue:", discount.calculate_customer_money())

    print("----- Take payment -----")
    print("Customer1 money before payment:", customer1.amount_of_money)
    print("Hapoalim revenue before payment:", hapoalim.amount_of_revenue)

    hapoalim.take_payment(customer1, 1000)

    print("Customer1 money after payment:", customer1.amount_of_money)
    print("Hapoalim revenue after payment:", hapoalim.amount_of_revenue)

    print("----- Take payment from wrong customer -----")
    hapoalim.take_payment(customer6, 1000)

    print("----- Customer get payment -----")
    print("Customer1 money before salary:", customer1.amount_of_money)

    customer1.get_payment(5000)

    print("Customer1 money after salary:", customer1.amount_of_money)

    print("----- Company customer validation -----")

    try:
        bad_hapoalim = Hapoalim(
            4,
            "bad hapoalim",
            10,
            10000,
            5000,
            [customer1, company_customer1]
        )
    except ValueError as e:
        print(e)
