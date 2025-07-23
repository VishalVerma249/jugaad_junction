from django.db import models
from post.models import PostProblem
from django.contrib.auth.models import User
# Create your models here.
class Jugaads(models.Model):
    problem =models.ForeignKey(PostProblem, on_delete=models.CASCADE, related_name="jugaads")# kis problem ka solution he 
    user=models.ForeignKey(User,on_delete=models.CASCADE)# kon user solution post kar rha he 
    content=models.TextField()# kya solution post kar rha he 
    jugaadpostTime=models.DateTimeField(auto_now_add=True)# kab solution post kar rha he 
#========emoji ke reaction ke liye ===========
