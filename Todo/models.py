from django.db import models
from Auth.models import User

choices = [
    ("COMPLETED", "completed"),
    ("PENDING", "pending"),
    ("IN_PROGRESS", "inprogress")
]
# Create your models here.
class todo(models.Model):
    user = models.ForeignKey(User , on_delete= models.CASCADE, blank= True, null= True)
    title = models.CharField(max_length= 30)
    description = models.CharField()
    created_at = models.DateTimeField(auto_now_add= True)
    status = models.CharField(max_length=20, choices= choices , default= "PENDING")

    # def __str__(self):
    #     return self.title


