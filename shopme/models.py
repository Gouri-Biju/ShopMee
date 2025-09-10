from django.db import models

# Create your models here.
class Login(models.Model):
    uname=models.CharField(max_length=100)
    pwd=models.CharField(max_length=100)
    user_type=models.CharField(max_length=100)
    
class Seller(models.Model):
    login_id=models.OneToOneField(Login, on_delete=models.CASCADE)
    shop_name=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    landmark=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    status=models.CharField(max_length=100)
    
class DeliveryBoys(models.Model):
    login_id=models.OneToOneField(Login, on_delete=models.CASCADE)
    fname=models.CharField(max_length=100)
    lname=models.CharField(max_length=100)
    hname=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    pincode=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    
class User(models.Model):
    login_id=models.OneToOneField(Login, on_delete=models.CASCADE)
    fname=models.CharField(max_length=100)
    lname=models.CharField(max_length=100)
    hname=models.CharField(max_length=100)
    pincode=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    
class Category(models.Model):
    category_name=models.CharField(max_length=100)

class Products(models.Model):
    category_id=models.OneToOneField(Category, on_delete=models.CASCADE)
    seller_id=models.OneToOneField(Seller, on_delete=models.CASCADE)
    pname=models.CharField(max_length=100)
    details=models.CharField(max_length=100)
    price=models.CharField(max_length=100)
    image=models.FileField(upload_to='product_images')

class Order_master(models.Model):
    user_id=models.OneToOneField(User, on_delete=models.CASCADE)
    seller_id=models.OneToOneField(Seller, on_delete=models.CASCADE)
    date_time=models.DateTimeField()
    total=models.CharField(max_length=100)
    status=models.CharField(max_length=100)
    
class Set_to_Deliver(models.Model):
    deliveryboy_id=models.OneToOneField(DeliveryBoys, on_delete=models.CASCADE)
    ordermaster_id=models.OneToOneField(Order_master, on_delete=models.CASCADE)
    status=models.CharField(max_length=100)
    
class Order_details(models.Model):
    ordermaster_id=models.OneToOneField(Order_master, on_delete=models.CASCADE)
    product_id=models.OneToOneField(Products, on_delete=models.CASCADE)
    amount=models.CharField(max_length=100)
    quantity=models.CharField(max_length=100)
    
class Delivery(models.Model):
    ordermaster_id=models.OneToOneField(Order_master, on_delete=models.CASCADE)
    boy_id=models.OneToOneField(DeliveryBoys, on_delete=models.CASCADE)    
    status=models.CharField(max_length=100)
    pickup_Date_time=models.DateTimeField()
    delivery_Date_time=models.DateTimeField()
    
class Complaint(models.Model):
    user_id=models.OneToOneField(User, on_delete=models.CASCADE)
    complaint=models.CharField(max_length=500)
    reply=models.CharField(max_length=500)
    date_time=models.DateTimeField()

class Stocks(models.Model):
    product_id=models.OneToOneField(Products, on_delete=models.CASCADE)
    quantity=models.IntegerField()
    date_time=models.DateTimeField()
    
class Suggestions(models.Model):
    user_id=models.OneToOneField(User, on_delete=models.CASCADE)
    product_id=models.OneToOneField(Products, on_delete=models.CASCADE)
    
class Rating(models.Model):
    user_id=models.OneToOneField(User, on_delete=models.CASCADE)
    product_id=models.OneToOneField(Products, on_delete=models.CASCADE)
    ratings=models.CharField(max_length=100)
    review=models.CharField(max_length=500)
    date_time=models.DateTimeField()
    
class Store(models.Model):
    login_id=models.OneToOneField(Login, on_delete=models.CASCADE)
    seller_id=models.OneToOneField(Seller, on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    email=models.CharField(max_length=100)

class Damaged(models.Model):
    product_id=models.OneToOneField(Products,on_delete=models.CASCADE)
    store_id=models.OneToOneField(Store, on_delete=models.CASCADE)
    date_time=models.DateTimeField()
    status=models.CharField(max_length=100)
    
class Chat(models.Model):
    sender_id=models.CharField(max_length=100)
    reciever_id=models.CharField(max_length=100)
    chat=models.CharField(max_length=200)
    sender_type=models.CharField(max_length=100)  # 'seller', 'store', etc.
    reciever_type=models.CharField(max_length=100)  # 'seller', 'store
    date_time=models.DateTimeField()

class Product_request(models.Model):
    seller_id=models.OneToOneField(Seller, on_delete=models.CASCADE)
    product_id=models.OneToOneField(Products, on_delete=models.CASCADE)
    date_time=models.DateTimeField()
    
    