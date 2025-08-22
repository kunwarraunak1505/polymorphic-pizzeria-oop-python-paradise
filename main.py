import datetime

class Pizza:
    def __init__(self, name, price, ingredients):
        self.name = name
        self.price = price
        self.ingredients = ingredients

    def __str__(self):
        return f"{self.name} Pizza: ${self.price:.2f} - Ingredients: {', '.join(self.ingredients)}"

class MargheritaPizza(Pizza):
    def __init__(self):
        super().__init__("Margherita", 8.99, ["tomato sauce", "mozzarella"])

class PepperoniPizza(Pizza):
    def __init__(self):
        super().__init__("Pepperoni", 10.99, ["tomato sauce", "mozzarella", "pepperoni"])

class VegetarianPizza(Pizza):
    def __init__(self):
        super().__init__("Vegetarian", 9.99, ["tomato sauce", "mozzarella", "mushrooms", "onions", "peppers"])

class Order:
    def __init__(self, pizzas, order_time=None):
        self.pizzas = pizzas
        self.order_time = order_time if order_time else datetime.datetime.now()
        self.total_price = sum(pizza.price for pizza in pizzas)

    def __str__(self):
        order_details = f"Order placed at: {self.order_time.strftime('%Y-%m-%d %H:%M:%S')}\n"
        order_details += "\n".join(str(pizza) for pizza in self.pizzas)
        order_details += f"\nTotal: ${self.total_price:.2f}"
        return order_details

# Sample Menu and Order
menu = [MargheritaPizza(), PepperoniPizza(), VegetarianPizza()]
order = Order([menu[0], menu[1]])

# Print the menu and the order
print("Menu:")
for pizza in menu:
    print(pizza)

print("\nOrder:")
print(order)

#Example of polymorphism - adding a new pizza type easily
class HawaiianPizza(Pizza):
    def __init__(self):
        super().__init__("Hawaiian", 11.99, ["tomato sauce", "mozzarella", "ham", "pineapple"])

new_pizza = HawaiianPizza()
print("\nNew Pizza added to menu:")
print(new_pizza)

new_order = Order([new_pizza, menu[2]])
print("\nNew Order:")
print(new_order)