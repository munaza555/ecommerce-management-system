class Product:
    def __init__(self,name,id,price,stock):
        self.name=name
        self.id=id
        self.price=price
        self.stock=stock
    def display_product(self):
        print('product name', self.name)
        print('product id ', self.id)
        print('product price ', self.price)
        print('Total Stock is ',self.stock)
    def update_stock(self,quantity,action):
        if quantity<=0:
            print('invalid quantity')
            return
        if action=='sale':
            if quantity>self.stock:
                print('not enough stock')
            else:
                self.stock-=quantity
                print(f"remaining stock is {self.stock} item sold {quantity}")
        elif action=='restock':
            self.stock+=quantity
            print(f"new stock is {self.stock}")
        else:
            print('enter valid action only sale/restock')
class User:
    def __init__(self,user_id,name,email,password):
        self.user_id=user_id
        self.name=name
        self.email=email
        self.password=password
        self.is_logedin=False
    def display_user(self):
        print("user id is ",self.user_id)
        print('user name is ',self.name)
        print('user email is ',self.email)
        print('user password is ',self.password)
    def login(self,input_email,input_password):
        if input_email ==self.email and input_password==self.password:
            self.is_logedin=True
            print('user logged in successfully')
        else:
            print('invalid credential')
    def logout(self):
        if self.is_logedin:
            print('user logout successfully')
            self.is_logedin=False
        else:
            print('user already loggedout')
class Cart():
    def __init__(self):
        self.items=[]
    def add_prod(self,product):
        self.items.append(product)
    def display_prod(self):
        if len(self.items)>=1:
            for product in self.items:
                product.display_product()
        else:
            print('There is no item in cart')
    def rem_prod(self,product):
        if product in self.items:
            self.items.remove(product)
            print('product remove succesfully')
        else:
            print('product not found in cart')
    def total_price(self):
        total=0
        for product in self.items:
            total+=product.price
        return total
class Order():
    def __init__(self):
        self.orders=[]
    def add_order(self,c):
        if len(c.items)==0:
            print('there is no product in cart')
        else:    
            self.orders.append(c.items.copy())
    def show_order(self):
        if len(self.orders)>=1:
            for order in self.orders:
                for product in order:
                    product.display_product()
        else:
            print('there is no order in order list')
class Ecomercesystem():
    def __init__(self):
        self.users=[]
        self.products=[]
        self.orders=[]
    def register_user(self,user):
        self.users.append(user)
        print('user register')
    def display_users(self):
        for user in self.users:
           user.display_user()
    def remove_user(self,user):
        self.users.remove(user)

    def add_product(self):
        name=input('enter product name ')
        id=int(input('enter id '))
        price=float(input('enter price '))
        stock=int(input('enter stock' ))
        p=Product(name,id,price,stock)
        self.products.append(p)
        print('product added')
    def remove_product(self,product):
        self.products.remove(product)
        print('product remove successfully')
    def display_product(self):
        if self.products:
            for product in self.products:
                print('product is ')
                product.display_product()
        else:
            print('no item left')




u=User(input('enter user id '),input('enter name '),input('email '),input('password '))
c=Cart()
o=Order()
e=Ecomercesystem()


u.login(u.email,u.password)
u.logout()


e.add_product()
e.display_product()


if e.products:
    e.display_product()
    product=e.products[0]
    c.add_prod(product)
else:
    print('no product')
