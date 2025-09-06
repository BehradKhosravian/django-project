from django.urls import path
from .views import JobListView, JobDetailView
from .views import JobListView, JobDetailView, ApplyForJobView

urlpatterns = [
    path("", JobListView.as_view(), name="job_list"),
    path("<int:pk>/", JobDetailView.as_view(), name="job_detail"),
    path("<int:pk>/apply/", ApplyForJobView.as_view(), name="apply_for_job"),
]
