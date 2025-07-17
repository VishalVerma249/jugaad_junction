from django.db import models
from post.models import PostProblem

# Create your models here.
class Jugaads(models.Model):
    content=models.TextField()
    jugaadpostTime=models.DateTimeField(auto_now_add=True)