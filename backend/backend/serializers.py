from rest_framework import serializers
from .models import Product, Price, DailyLowestPrice

class ProductSerializer(serializers.ModelSerializer):
    def validate_product(self, data):
        return data
    class Meta:
        model = Product
        fields = ['chip', 'manufacturer', 'msrp']


class PriceSerializer(serializers.ModelSerializer):
    def validate_price(self, data):
        return data
    class Meta:
        model = Price
        fields = ['id', 'product', 'brand', 'shop', 'price', 'full_name', 'url', 'timestamp']

class DailyLowestPriceSerializer(serializers.ModelSerializer):
    def validate_price(self, data):
        return data
    class Meta:
        model = DailyLowestPrice
        fields = ['product', 'price']
