# รายการสินค้า
product_list = []

# เพิ่มสินค้าใหม่
def add_product(product_list):
    name = input("กรอกชื่อสินค้า: ")
    quantity = int(input("กรอกจำนวนสินค้า: "))
    product = {"name": name, "quantity": quantity}
    product_list.append(product)

# แสดงรายการสินค้า
def show_products(product_list):
    print("Product List:")
    for i, product in enumerate(product_list, start=1):
        print(f"{i}. {product['name']} - {product['quantity']} units")

# ทดสอบโปรแกรม
add_product(product_list)
add_product(product_list)
show_products(product_list)
