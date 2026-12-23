from product_manager import ProductManager
from product import Product
from cart import Cart
import random

if __name__ == "__main__":
    data:list[Product] = [Product("Laptop", 999.99, 10), Product("Smartphone", 499.99, 20), Product("Headphones", 199.99, 15),
                          Product("Monitor", 299.99, 5), Product("Keyboard", 49.99, 25),    
                          Product("NEW Mouse", 29.99, 30), Product("Printer", 149.99, 8), Product("Webcam", 89.99, 12),
                          Product("External Hard Drive", 79.99, 18), Product("USB Flash Drive", 19.99, 50),
                          Product("NEW Router", 59.99, 10), Product("Speakers", 99.99, 14), Product("Microphone", 129.99, 7),
                          Product("Graphics Card", 399.99, 6), Product("NEW Motherboard", 249.99, 9), Product("RAM", 79.99, 20), 
                          Product("NEW CPU", 299.99, 11), Product("Power Supply", 89.99, 13),]

    manager:ProductManager = ProductManager(data) #Passing the list of products to the ProductManager
    manager.add_product(Product("Tablet", 299.99, 15)) #Adding a new product to the list

    print("Products Information:")
    print(manager.get_products_info()) #Printing the information of all products
    print(f"\nTotal Price of All Products: ${manager.get_total_products_price():.2f}") #Printing the total price of all products

    cart:Cart = Cart() #Creating a new cart
    for _ in range(3): #Adding 3 random products to the cart
        random_product:Product = random.choice(manager.products)
        cart.add_to_cart(random_product, 1) #Adding the random product to the cart

    print(f"\nCart Items:\n{cart.get_cart_items_info()}") #Printing the information of all items in the cart
    print(f"\nTotal Price in Cart: ${cart.get_cart_total():.2f}") #Printing the total price of all items in the cart