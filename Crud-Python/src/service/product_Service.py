from dao.product_Dao import ProductDao

class ProductService:

    def __init__(self):
        self.dao = ProductDao()

    def addProduct(self, product):
        return self.dao.insert(product)

    def  updateProduct(self,product):
        return self.dao.update(product)

    def getProductById(self,id):
        return self.dao.getProductById(id)

    def deleteProduct(self,id):
        return self.dao.delete(id)