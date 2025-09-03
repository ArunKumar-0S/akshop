from django.db import models

class customer_register_model(models.Model):
    id=models.AutoField(primary_key=True)
    name=models.CharField(max_length=50)
    mail=models.CharField(max_length=50)
    mobile=models.CharField(max_length=10)
    password=models.CharField(max_length=50)
    status=models.CharField(default='active',max_length=50,editable=False)
    class meta:
        db_table='customer_register'

class product_model(models.Model):
    id=models.AutoField(primary_key=True)
    name=models.CharField(max_length=50)
    description=models.TextField()
    price=models.IntegerField()
    image=models.FileField(upload_to='product_images')
    status=models.CharField(default='active',max_length=50,editable=False)
    class meta:
        db_table='product_model'

class cart_model(models.Model):
    id=models.AutoField(primary_key=True)
    cust_id=models.IntegerField()
    product_id=models.IntegerField()
    product_name=models.CharField(max_length=50)
    product_price=models.IntegerField()
    status=models.CharField(default='active',max_length=50,editable=False)
    class meta:
        db_table='cart_register'