from django.db import models

# Create your models here.
class Employee(models.Model):
    roles = [
    ('Admin','Admin'),
    ('Manager','Manager'),
    ('Team Leader','Team_Leader'),
    ('Employee','Employee')
    ]
    
    department = [
    ('Operation','Operation'),
    ('Sales','Sales' ),
    ('Account','Account'),
    ('IT','IT')
    ]
    
    SrNo = models.AutoField(primary_key=True)
    First_Name = models.CharField(max_length=100)
    Last_Name = models.CharField(max_length=100)
    Email = models.EmailField(max_length=255,unique=True)
    Mobile_Number = models.CharField(max_length=12)
    Role = models.CharField(max_length=100,choices= roles)
    Department = models.CharField(max_length=100,choices=department)
    Date_of_Joining = models.DateField(auto_now_add=True)
    Username = models.CharField(max_length=100)
    Password = models.CharField(max_length=10)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)