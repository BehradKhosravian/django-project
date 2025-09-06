from django.urls import path
from .views import JobSeekerSignUpView, EmployerSignUpView
from django.contrib.auth import views as auth_views


urlpatterns = [
    path("signup/jobseeker/", JobSeekerSignUpView.as_view(), name="jobseeker_signup"),
    path("signup/employer/", EmployerSignUpView.as_view(), name="employer_signup"),
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="registration/login.html"),
        name="login",
    ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]
