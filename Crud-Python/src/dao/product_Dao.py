from config.db import getConnection
from model.Product import Product


class ProductDao:

    def insert(self,product):
        connection = getConnection()
        cursor = connection.cursor()


        sql = """
        
            INSERT INTO products(name, price, quantity, description)
            VALUES(%s,%s,%s,%s)
        
        """

        cursor.execute(
            sql,
            (
                product.name,
                product.price,
                product.quantity,
                product.description
            )
        )
        connection.commit()
        cursor.close()
        connection.close()

    def getProductById(self,id):
        connection = getConnection()
        cursor = connection.cursor()
        sql = """
        SELECT name, price, quantity, description
        FROM products
        WHERE id = %s
        """

        cursor.execute(
            sql,
            (
                id,
            )
        )
        row =cursor.fetchone()
        if row:
            product = Product(name=row[0], price=row[1], quantity=row[2], description=row[3])
            cursor.close()
            connection.close()
            return product

        cursor.close()
        connection.close()
        return None

    def update(self,product):
        connection = getConnection()
        cursor = connection.cursor()
        sql = """
        UPDATE products
        SET name = %s,
            price = %s,
            quantity = %s,
            description = %s
        WHERE id = %s
        """
        cursor.execute(
            sql,
            (
                product.name,
                product.price,
                product.quantity,
                product.description,
                product.id
            )
        )
        connection.commit()
        cursor.close()
        connection.close()

    def delete(self,id):
        connection = getConnection()
        cursor = connection.cursor()
        sql = """
        DELETE FROM products
        WHERE id = %s
        """
        cursor.execute(
            sql,
            (
                (id,)
            )
        )
        connection.commit()
        cursor.close()
        connection.close()