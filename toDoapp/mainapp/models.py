from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class toDoList(models.Model): 
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="todolists", null=True)
    listname = models.CharField(max_length=200)
    def __str__(self):
        return self.listname

class Item(models.Model):
    todolist = models.ForeignKey(toDoList, on_delete=models.CASCADE)
    text = models.CharField(max_length=200)
    complete = models.BooleanField(default=False)

    def __str__(self):
        return self.text
    

