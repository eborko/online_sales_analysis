from product import Product

class ProductManager:
    def __init__(self, products: list[Product]):
        self.products: list[Product] = products

    def add_product(self, product: Product):
        self.products.append(product)

    def get_products_info(self):
        info:str = "\n".join(product.get_info() for product in self.products)
        return info
    
    def get_total_products_price(self):
        return sum(product.price * product.get_quantity() for product in self.products)