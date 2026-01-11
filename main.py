class Product:
    def __init__(self, name, price, available=True):
        self.name = name
        self.price = price
        self.available = available


class Cart:
    def __init__(self):
        self.items = []

    def add_product(self, product):
        if product.available:
            self.items.append(product)

    def remove_product(self, product):
        if product in self.items:
            self.items.remove(product)

    def total_price(self):
        total = 0
        for product in self.items:
            total += product.price
        return total


p1 = Product("Телефон", 10000)
p2 = Product("Навушники", 2000)

cart = Cart()
cart.add_product(p1)
cart.add_product(p2)

print(cart.total_price())