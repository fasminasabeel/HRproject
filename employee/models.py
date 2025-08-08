from django.db import models
ROLE_CHOICES = (
    ('employee', 'Employee'),
    ('client', 'Client'),
)
class Employee(models.Model):
    first_name = models.CharField(max_length=50, default="")
    last_name = models.CharField(max_length=50, default="")
    email = models.EmailField(default="")
    department = models.CharField(max_length=100, default="General")
    mobile_number = models.CharField(max_length=15, default="")
    username = models.CharField(max_length=150, unique=True ,null=True, blank=True)
    password = models.CharField(max_length=128, default="")
    date_of_hire = models.DateField(null=True, blank=True)
    blood_group = models.CharField(max_length=3, default="N/A")
    address = models.TextField(default="Not Provided")
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='employee')
    def __str__(self):
        return f"{self.first_name} {self.last_name}"



# Create your models here.
