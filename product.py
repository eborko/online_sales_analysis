class Product:
    def __init__(self, name, price, quantity):
        self.name:str = name
        self.price:float = price
        self.__quantity:int = quantity # This is a private attribute because we have to use a method to actualize it.

    def get_info(self):
        return f"Product Name: {self.name}, Price: ${self.price:.2f}, Quantity: {self.__quantity}"

    def get_quantity(self):
        return self.__quantity

    def set_quantity(self, quantity):
        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")
        self.__quantity = quantity