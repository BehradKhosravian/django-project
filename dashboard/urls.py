from django.urls import path
from .views import (
    EmployerDashboardView,
    CreateJobView,
    UpdateJobView,
    DeleteJobView,
    JobSeekerDashboardView,
)

urlpatterns = [
    path("", EmployerDashboardView.as_view(), name="employer_dashboard"),
    path("jobs/create/", CreateJobView.as_view(), name="create_job"),
    path("jobs/<int:pk>/update/", UpdateJobView.as_view(), name="update_job"),
    path("jobs/<int:pk>/delete/", DeleteJobView.as_view(), name="delete_job"),
    path("jobseeker/", JobSeekerDashboardView.as_view(), name="jobseeker_dashboard"),
]
