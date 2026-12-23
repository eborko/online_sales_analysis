from product import Product

class Cart:
    def __init__(self):
        self.__cart_items: list[Product] = [] 

    def add_to_cart(self, product: Product, quantity: int):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        if quantity > product.get_quantity():
            raise ValueError(f"Not enough stock for {product.name}. Available: {product.get_quantity()}")
        
        product.set_quantity(product.get_quantity() - quantity)
        self.__cart_items.append((product, quantity))

    def get_cart_total(self):
        return sum(product.price * quantity for product, quantity in self.__cart_items)

    def get_cart_items_info(self):
        info:str = "\n".join(f"{product.get_info()}, Quantity in Cart: {quantity}" for product, quantity in self.__cart_items)
        return info