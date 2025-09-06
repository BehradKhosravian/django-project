from django.contrib.auth.forms import UserCreationForm
from django.db import transaction
from .models import User

class JobSeekerSignUpForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
    
    @transaction.atomic
    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = User.Role.JOB_SEEKER
        if commit:
            user.save()
        return user
    

class EmployerSignUpForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User

    @transaction.atomic
    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = User.Role.EMPLOYER
        if commit:
            user.save()
        return user