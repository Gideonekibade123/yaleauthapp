from django.db import models
from django.contrib.auth.models import User

# Create your models here.
GENDER=(
    ('Male', 'Male'),
    ('Female', 'Female'),
)
class profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE) 
    fullname = models.CharField(max_length=50)
    username = models.CharField(max_length=50, unique=True)
    email = models.EmailField(unique=True)
    gender = models.CharField(max_length=6, choices=GENDER)
    phone = models.CharField(max_length=15)
    photo = models.ImageField(upload_to="profile_photos", default="", null=True, blank=True)

    def __str__(self):
        return  self.fullname