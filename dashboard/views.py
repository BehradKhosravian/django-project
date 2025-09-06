from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from jobs.models import Job
from .forms import JobForm
from jobs.models import Job, Application # Application را اضافه کنید




class EmployerRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return (
            self.request.user.is_authenticated and self.request.user.role == "EMPLOYER"
        )


class EmployerDashboardView(LoginRequiredMixin, EmployerRequiredMixin, ListView):
    model = Job
    template_name = "dashboard/employer_dashboard.html"
    context_object_name = "jobs"

    def get_queryset(self):
        return Job.objects.filter(employer=self.request.user)


class CreateJobView(LoginRequiredMixin, EmployerRequiredMixin, CreateView):
    model = Job
    form_class = JobForm
    template_name = "dashboard/job_form.html"
    success_url = reverse_lazy("employer_dashboard")

    def form_valid(self, form):
        form.instance.employer = self.request.user

        print("Form is valid and is being saved!")

        return super().form_valid(form)


class JobOwnerRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        job = self.get_object()
        return self.request.user == job.employer


class UpdateJobView(
    LoginRequiredMixin, EmployerRequiredMixin, JobOwnerRequiredMixin, UpdateView
):
    model = Job
    form_class = JobForm
    template_name = "dashboard/job_form.html"
    success_url = reverse_lazy("employer_dashboard")


class DeleteJobView(
    LoginRequiredMixin, EmployerRequiredMixin, JobOwnerRequiredMixin, DeleteView
):
    model = Job
    template_name = "dashboard/job_confirm_delete.html"
    success_url = reverse_lazy("employer_dashboard")


class JobSeekerRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return (
            self.request.user.is_authenticated
            and self.request.user.role == "JOB_SEEKER"
        )


class JobSeekerDashboardView(LoginRequiredMixin, JobSeekerRequiredMixin, ListView):
    model = Application
    template_name = "dashboard/jobseeker_dashboard.html"
    context_object_name = "applications"

    def get_queryset(self):
        return Application.objects.filter(applicant=self.request.user).order_by(
            "-applied_at"
        )
