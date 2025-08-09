from django.db import models
from django.conf import settings



class Product(models.Model):
    CATEGORY_CHOICES = [
        ('vegetable', 'Vegetable'),
        ('fruit', 'Fruit'),
        ('grain', 'Grain'),
        ('dairy', 'Dairy'),
    ]
    farmer      =   models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    name        =   models.CharField(max_length=100)
    category    =   models.CharField(max_length=20,choices=CATEGORY_CHOICES)
    price_per_kg    =   models.DecimalField(max_digits=6,decimal_places=2)
    quantity        =   models.CharField(max_length=100)
    available_from  =   models.DateField()
    image       =   models.ImageField(upload_to='product_images/',blank=True,null=True)
    is_approved     =   models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name}by{self.farmer.username}"

