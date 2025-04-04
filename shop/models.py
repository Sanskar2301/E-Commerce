
from django.db import models
from django.utils import timezone
class Product(models.Model):
    product_id=models.AutoField
    product_name=models.CharField(max_length=500)
    category=models.CharField(max_length=50,default="")
    subcategory=models.CharField(max_length=50,default="")
    price=models.IntegerField(default=0)
    desc=models.CharField(max_length=300)
    pub_date=models.DateField()
    image=models.ImageField(upload_to="shop/images",default="")

    class Meta:
        db_table = 'Product' 
    def __str__(self):
        return self.product_name
    
class Contact(models.Model):
    msg_id=models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=50,default="")
    phone = models.CharField(max_length=15,default="")
    subject = models.CharField(max_length=200)
    message = models.CharField(max_length=500,default="")
    
    def __str__(self):
        return self.name 
class OrderUpdate(models.Model):
    update_id= models.AutoField(primary_key=True)
    order_id= models.IntegerField(default="")
    update_desc= models.CharField(max_length=5000)
    timestamp= models.DateField(auto_now_add= True)

    def __str__(self):
        return self.update_desc[0:7] + "..."
class Order(models.Model):
    id = models.BigAutoField(primary_key=True, serialize=False)
    name = models.CharField(max_length=255)
    email = models.EmailField(max_length=254, unique=True)
    address = models.TextField()
    zip_code = models.CharField(max_length=10)
    phone = models.CharField(max_length=15)
    state = models.CharField(max_length=100)
    
    PAYMENT_METHOD_CHOICES = [
        ('COD', 'Cash on Delivery'),
        ('Card', 'Card Payment'),
    ]
    payment_method = models.CharField(choices=PAYMENT_METHOD_CHOICES, max_length=10)
    
    created_at = models.DateTimeField(default=timezone.now)