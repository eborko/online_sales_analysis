# Online Sales Analysis

This project was created to learn Git and GitHub.
It contains the following classes: **Product**, **ProductManager**, and **Cart**.

## About the classes

### Class Product
Represents a single product in stock.

**Attributes:**
- `name` (str): the product name
- `price` (float): the price of one unit
- `quantity` (int): the number of units in stock. It is private, so it can only be read and changed through the methods below.

**Methods:**
- `get_info()`: returns a string with the product's name, its price (to two decimal places) and its quantity in stock.
- `get_quantity()`: returns the current quantity in stock.
- `set_quantity(quantity)`: sets a new quantity in stock. Raises `ValueError` if the quantity is negative.

### Class ProductManager
Manages a list of products.

**Attributes:**
- `products` (list[Product]): the list of managed products

**Methods:**
- `add_product(product)`: adds a product to the list.
- `get_products_info()`: returns the info for all products, one product per line.
- `get_total_products_price()`: returns the total value of all products in stock (price × quantity, summed over all products).
- `remove_product(product_name)`: removes every product with the given name from the list.

### Class Cart
Represents a shopping cart.

**Attributes:**
- `cart_items` (list): a private list of `(product, quantity)` pairs added to the cart

**Methods:**
- `add_to_cart(product, quantity)`: adds the given quantity of a product to the cart and lowers the product's stock by the same amount. Raises `ValueError` if the quantity is zero or less, or if there is not enough stock.
- `get_cart_total()`: returns the total price of the cart (price × quantity, summed over all items).
- `get_cart_items_info()`: returns the info for each item in the cart, one item per line, with the quantity in the cart added.

## Main Method:
`main.py` is the entry point of the program. When run, it does the following:

1. Creates a list of 18 sample products (laptops, monitors, keyboards, and so on), each with a name, a price and a quantity in stock.
2. Passes the list to a `ProductManager` and adds one more product, a **Tablet**, with `add_product()`.
3. Prints the info for all products with `get_products_info()`.
4. Prints the total value of all products in stock with `get_total_products_price()`.
5. Creates an empty `Cart` and adds 3 randomly chosen products to it, 1 unit each, with `add_to_cart()`. Each addition lowers that product's stock by 1. The same product can be chosen more than once.
6. Prints the info for every item in the cart with `get_cart_items_info()`.
7. Prints the total price of the cart with `get_cart_total()`.

Prices are printed to two decimal places. Because the cart products are chosen at random, the cart output changes on every run.
