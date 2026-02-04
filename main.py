from product import Product
from product_manager import ProductManager

manager = ProductManager()

p1 = Product("Laptop", 1200, 5)
p2 = Product("Mouse", 25, 20)
p3 = Product("Keyboard", 70, 10)

manager.add_product(p1)
manager.add_product(p2)
manager.add_product(p3)

manager.display_products()
print("Total inventory value:", manager.total_inventory_value())


from cart import Cart
import random

cart = Cart()

for product in random.sample(manager.products, 3):
    cart.add_to_cart(product)

cart.display_cart()
print("Total to pay:", cart.total_price())
