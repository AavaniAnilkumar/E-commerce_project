from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=50)
    description= models.CharField(max_length=100)
    c_image = models.ImageField(upload_to="category_image")

    def __str__(self):
        return self.name

class protable(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    pro_name=models.CharField(max_length=50)
    qty=models.IntegerField()
    price = models.IntegerField()
    p_image=models.ImageField(upload_to="p_image")