from django.db import models

# Create your models here.
class Recipe(models.Model):
    name = models.CharField(max_length=200)
    ingredients = models.TextField()
    instructions = models.TextField()
    cooking_time = models.IntegerField()
    recipe_image = models.ImageField(upload_to='recipe_images/',blank = True,null = True)
