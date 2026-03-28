from django.db import models

class Product(models.Model):
    chip = models.CharField(max_length=16, primary_key=True, unique=True)  # rtx3090
    manufacturer = models.CharField(max_length=8)  # nvidia
    msrp = models.IntegerField()  # 1499
    readable = models.CharField(max_length=16, null=True)  # RTX 3090
    def __str__(self):
        return f'{self.chip}'

class Brand(models.Model):
    brand = models.CharField(max_length=16, primary_key=True, unique=True)
    readable = models.CharField(max_length=16, null=True)
    # asus asrock msi gigabyte powercolor, nvidia, amd, intel, asus, apple, gigabyte, zotac, evga, msi, sapphire

class Shop(models.Model):
    shop = models.CharField(max_length=16, primary_key=True, unique=True)
    readable = models.CharField(max_length=16, null=True)
    # morele xkom komputronik media_expert avans neonet sferis proline rtv_euro_agd

class Price(models.Model):
    id = models.AutoField(auto_created=True, primary_key=True, serialize=False) # , verbose_name='ID')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    shop = models.ForeignKey(Shop, on_delete=models.CASCADE)
    price = models.IntegerField()
    full_name = models.CharField(max_length=128)
    url = models.CharField(max_length=256)
    timestamp = models.DateTimeField()

    def __str__(self):
        return f'{self.full_name}'

class DailyLowestPrice(models.Model):
    # insert lowest prices for each product (just unique chip) once per day
    id = models.BigAutoField(auto_created=True, primary_key=True, serialize=False) # , verbose_name='ID')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)  # unique per timestamp
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    shop = models.ForeignKey(Shop, on_delete=models.CASCADE)
    price = models.IntegerField()
    full_name = models.CharField(max_length=128)
    timestamp = models.DateTimeField()

    def __str__(self):
        return f'{self.full_name}'

    class Meta:
        db_table = "backend_daily_lowest_price"
