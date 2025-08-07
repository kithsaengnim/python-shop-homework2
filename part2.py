# คลาสแทนสินค้าแต่ละชิ้น
class Product:
    def __init__(self, name, quantity):
        self.name = name
        self.quantity = quantity

# คลาสแทนร้านค้า (มีสินค้าเก็บไว้)
class Store:
    def __init__(self):
        self.__products = []  # รายการสินค้า (private)

    def add_product(self, name, quantity):
        new_product = Product(name, quantity)
        self.__products.append(new_product)

    def show_products(self):
        print("Product List:")
        for i, product in enumerate(self.__products, start=1):
            print(f"{i}. {product.name} - {product.quantity} units")

# ----------------------------
# ทดสอบการทำงานของโปรแกรม
# ----------------------------

my_store = Store()
my_store.add_product("Laptop", 15)
my_store.add_product("Mouse", 50)
my_store.show_products()
