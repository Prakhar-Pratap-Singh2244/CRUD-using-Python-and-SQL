class Product:
    def __init__(self,id=None,name="",price=0,quantity=0,description=""):
        self.id = id
        self.name = name
        self.price = price
        self.quantity = quantity
        self.description = description

    def __str__(self):
        return (
            f"ID: {self.id} \n"
            f"Name: {self.name} \n"
            f"Price: {self.price} \n"
            f"Quantity: {self.quantity} \n"
            f"Description: {self.description} \n"
        )

