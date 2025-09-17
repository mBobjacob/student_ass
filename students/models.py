from django.db import models

# Create your models here.
class student(models.Model):
    fname = models.TextField()
    lname = models.TextField()
    email = models.TextField()
    gender = models.TextField()
    phone = models.TextField()
    dob = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)


