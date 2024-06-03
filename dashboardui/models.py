from django.db import models

# Create your models here.
from django.db.models import Model


class product(Model):
    name=models.TextField()
    description=models.TextField()
    price=models.TextField()
