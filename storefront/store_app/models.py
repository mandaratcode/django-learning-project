from django.db import models

# Create your models here.
# promotion - product
class Promotion(models.Model):
    description = models.CharField(max_length=255)
    discount = models.FloatField()
    
class Product(models.Model):
    # django auto creates id field primary key
    # if you do this it will not
    # (primary_key = True) 
    title = models.CharField(max_length=20)
    description = models.TextField()
    slug = models.SlugField(default='-') # or can make null= True
    price = models.DecimalField(max_digits=6,decimal_places=2)
    # always use Decimal field for monetary fields
    inventory = models.IntegerField()
    last_update = models.DateTimeField(auto_now=True)
    # auto_now_add sotres only first time 
    collection = models.ForeignKey('Collection',on_delete=models.PROTECT)
    promotions = models.ManyToManyField(Promotion)



class Customer(models.Model):
        # Constants
    MEMBERSHIP_BRONZE = 'B'
    MEMBERSHIP_SILVER = 'S'
    MEMBERSHIP_COPPER = 'C'

    # Choices
    MEMBERSHIP_CHOICES = [
        (MEMBERSHIP_BRONZE, 'Bronze'),
        (MEMBERSHIP_SILVER, 'Silver'),
        (MEMBERSHIP_COPPER, 'Copper'),
    ]
    first_name = models.CharField(max_length=20)
    last_name = models.CharField(max_length=30)
    email = models.EmailField(max_length=30)
    phone = models.CharField(max_length=255)
    birth_date = models.DateField(auto_created=True,null=True)
    # chioces 
    # iterable of two values

    membership = models.CharField(max_length=1,choices=MEMBERSHIP_CHOICES,default=MEMBERSHIP_BRONZE)

    

class Order(models.Model):
    PAYMENT_STAUS_PENDING = 'P'
    PAYMENT_STAUS_COMPLETE = 'C'
    PAYMENT_STAUS_FAILED = 'F'
    PAYMENT_ITERABLE = [
        (PAYMENT_STAUS_COMPLETE,'COMPLETE'),
        (PAYMENT_STAUS_FAILED,'FAILED'),
        (PAYMENT_STAUS_PENDING,'PENDING')

    ]

    placed_at = models.DateTimeField(auto_now_add=True)
    payment_status = models.CharField(max_length=1,choices=PAYMENT_ITERABLE)
    Customer = models.ForeignKey(Customer,on_delete=models.PROTECT)

class Address(models.Model):
    
    street = models.CharField(max_length=255)
    city = models.CharField(max_length=255)
    # customer is parent 
    # so 
    Customer = models.ForeignKey(Customer,on_delete=models.CASCADE)

    # DJANGO CREATES THIS IN PARENT AUTO


class collection(models.Model):
    title = models.CharField(max_length=255)
    featured_product = models.ForeignKey(Product,on_delete=models.SET_NULL,null = True,related_name='+')
    

    

class Cart(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)

    


class OrderItem(models.Model):
    
    order = models.ForeignKey(Order,on_delete=models.PROTECT)
    cart = models.ForeignKey(Cart,on_delete=models.PROTECT)
    quantity = models.PositiveSmallIntegerField()
    unit_price = models.DecimalField(max_digits=6,decimal_places=2)


class CartItem(models.Model):
    cart = models.ForeignKey(Cart,on_delete=models.CASCADE)
    product  = models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField()




