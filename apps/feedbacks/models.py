from django.db import models
from django.db.models import CASCADE
from django.contrib.auth.models import User
from apps.ebooks.models import Ebook

# Create your models here.

class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    ebook = models.ForeignKey(Ebook, on_delete=models.CASCADE)
    review = models.TextField(null=False)

