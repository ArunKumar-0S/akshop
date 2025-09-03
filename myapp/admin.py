from django.contrib import admin
from .models import *
class User_Model_list(admin.ModelAdmin):
    list_display=[field.name for field in customer_register_model._meta.get_fields()]
admin.site.register(customer_register_model,User_Model_list)

class User_Model_list(admin.ModelAdmin):
    list_display=[field.name for field in product_model._meta.get_fields()]
admin.site.register(product_model,User_Model_list)

class Cart_Model_list(admin.ModelAdmin):
    list_display=[field.name for field in cart_model._meta.get_fields()]
admin.site.register(cart_model,Cart_Model_list)
