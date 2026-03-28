from django.contrib import admin
from .models import Product, Shop, Price

# Register your models here.
admin.site.register(Product)
admin.site.register(Shop)
admin.site.register(Price)