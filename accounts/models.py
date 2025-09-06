from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    
    class Role(models.TextChoices):
        JOB_SEEKER = 'JOB_SEEKER', 'کار جو'
        EMPLOYER = 'EMPLOYER', 'کار فرما'
    
    role = models.CharField(max_length=50, choices=Role.choices, verbose_name="نقش")
