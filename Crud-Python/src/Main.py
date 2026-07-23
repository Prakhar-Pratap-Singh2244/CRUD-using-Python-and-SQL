from service.product_Service import ProductService
from model.Product import Product

service = ProductService()

def menu():
    print("""
    1-Add Product
    2-Update Product
    3-Delete Product
    4-Get Product
    5-Exit    
    """)
    return int(input("Enter your choice: "))

while True:
    choice = menu()
    if choice == 1:
        name = input("Enter Product Name: ")
        price = int(input("Enter Product Price: "))
        quantity = int(input("Enter Product Quantity: "))
        description = input("Enter Product Description: ")
        product = Product(name=name, price=price, quantity=quantity, description=description)
        service.addProduct(product)
        print("Product Added!!")

    if choice == 2:
        target_id = int(input("Enter Product ID: "))
        new_name = input("Enter Product Name: ")
        new_price = int(input("Enter Product Price: "))
        new_quantity = int(input("Enter Product Quantity: "))
        new_description = input("Enter Product Description: ")
        product_to_update = Product(id=target_id,name=new_name, price=new_price, quantity=new_quantity, description=new_description)
        service.updateProduct(product_to_update)
        print("Product Updated!!")

    if choice == 3:
        product_id = int(input("Enter Product ID: "))
        service.deleteProduct(product_id)
        print("Product Deleted!!")

    if choice == 4:
        product_id = int(input("Enter Product ID: "))
        product = service.getProductById(product_id)

        if product:
            print(product)

        else:
            print("Product Not Found!!")

    if choice == 5:
        print("Thank you for your time!")
        break
    else:
        print("Invalid Choice!!")