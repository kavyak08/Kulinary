from django.db import models

class CategoryDb(models.Model):
    Category = models.CharField(max_length=100, null=True, blank=True)
    Description = models.TextField(max_length=300, null=True, blank=True)
    Image = models.ImageField(upload_to="category_images", null=True, blank=True)