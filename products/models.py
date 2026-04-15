from django.db import models

# Create your models here.
class Products(models.Model):
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10 , decimal_places=2)
    category = models.CharField(max_length=50, null=True, blank=True)
    description = models.TextField(max_length=100)
    quantity = models.IntegerField()
    date_added = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return self.name