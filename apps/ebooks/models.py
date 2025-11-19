from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Ebook(models.Model):
    name = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    url = models.URLField()
    tag = models.CharField(max_length=50)

class Bookmark(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    ebook = models.ForeignKey(Ebook, on_delete=models.CASCADE)



