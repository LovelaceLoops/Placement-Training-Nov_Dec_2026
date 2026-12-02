class BillingSystem():
    def __init__(self):
         self.menu = {
              "Espresso" : 120,
              "Latte" : 150,
              "Mocha" : 130,
              "Pasta" : 220,
              "Garlic Bread" : 110
         }
         self.orders = []
    def show_products(self):
         print("Product List")
         for items,rate in self.menu.items():
              print(f"{items} : {rate}")

    def calc_bill(self):
         total = 0
         item = int(input("How many items do u want to order? : "))
         count = item
         while count > 0:
            order = (input("What do you want to buy? : "))
            self.orders.append(order)
            if order in self.menu:
                qty = int(input("Enter quantity of the item"))
                rate = self.menu[order]
                cost = rate * qty
                total = total + cost
            count = count - 1
         print("-------- Ishara Coffee ---------")
         print(f"Total cost of all items: {total}")


bill = BillingSystem()
bill.show_products()
bill.calc_bill()
              
