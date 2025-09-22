from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    class Roles(models.TextChoices):
        STUDENT= 'STUDENT', 'student'
        TEACHER= 'TEACHER', 'Teacher'
        HOD= 'HOD' , 'head of department'
        FINANCE= 'FINANCE', 'finance'
        ADMIN = 'ADMIN', 'Admin'

    role=models.CharField(max_length=20, choices=Roles.choices,default=Roles.STUDENT)   
    date_of_birth= models.DateField(null=True, blank= True)
    address= models.Charfield(max_length=255, blank= True)
    phone_number= models.Charfield(max_length= 32, balnk= True)

    def _str_(self)-> str:
        return f"{self.username} ({self.role})"






























# Create your models here.
