from django.db import models

# Create your models here.
from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=255)                   # short text
    description = models.TextField(blank=True)                 # long text, optional
    price = models.DecimalField(max_digits=8, decimal_places=2)
    inventory = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)       # set automatically

    def __str__(self):
        return self.title