# Product
# Atributes: name, price, amount, code (unique ID)
# Methods: show_info(), adjust_stock()
# Inventary
# Atributes: products
# Methods: add_product(), search_by_code(), list_products_by_stock()
from python.inventory.id_gen import id_gen
from python.inventory.obj_validator import obj_val

class Product:
    def __init__(self,name,price,amount):
        self.name = name
        self.price = price
        self.amount = amount
        self.code = id_gen()
    
    
    def __repr__(self):
        return f"Name: {self.name} | Price: {self.price}$ | Amount: {self.amount} "


    def show_info(self):
        print(f"Name: {self.name}")
        print(f"Price: {self.price}$")
        print(f"Amount: {self.amount}")
        print(f"Code: {self.code}")

class Inventory:
    def __init__(self):
        self.products = []
    

    def add_products(self,product):
        if obj_val(product):
            if not isinstance(product,list):
                product = [product]

            else:
                for prd in product:
                    self.products.append(prd)
                    print(f"{prd.name} added successfully!")
        else:
            print(f"Invalid input. {product} is not an object")
            return None
    

    def delete_product(self,product):
        if obj_val(product):
            if self.products == []:
                print("The inventory is empty")
                return None
            elif not isinstance(product,list):
                try:
                    self.products.remove(product)
                except:
                    print("This product doesn't exist")
            else:
                for prd in product:
                    if prd in self.products:
                        self.products.remove(prd)
                        print(f"{prd.name} removed successfully!")
                    else:
                        print("This product doesn't exist")
        else:
            print(f"Invalid input. {product} is not an object")
    
    
    # def show_product_info(self,product):
    #     if obj_val(product):
    #         print("Of course:")
    #         product.show_info()
    #     else:
    #         print(f"Invalid input. {product} is not an object")
    
    
    def search_by_name(self,name):
        if self.products == []:
            print("The inventory is empthy")
            return None
        else: 
            for obj in self.products:
                if name.lower() == obj.name.lower():
                    obj.show_info()
                    break
                else:
                    print("Product not found.")

    
    def search_by_code(self,code):
        if self.products == []:
            print("The inventory is empthy")
            return None
        else: 
            for object in self.products:
                if object.code == code:
                    object.show_info()
                    break
            else:
                print("Product not found.")

    
    def list_products(self,by="name"):
        atrr_dic = {
            "name": lambda p: p.name,
            "price": lambda p: p.price,
            "amount": lambda p: p.amount
        }

        if by in atrr_dic:
            sorted_list = sorted(self.products,key=atrr_dic[by])
            for product in sorted_list:
                print(product.name)
                return
        else:
            print("You must choose to sort by name, price or amount")
            return None



laptop = Product("Laptop DELL",599,42)
macbook = Product("Macbook Pro M4",1829,32)
iphone = Product("IPhone 15 Pro Max",1499,36)
fridge = Product("Fridge Samsung",845,89)
mouse = Product("Logitec Mouse",20,12)
list_tec = [laptop,macbook,iphone,fridge]
inventory = Inventory()

inventory.add_products(laptop)
inventory.list_products()