from django.shortcuts import render
from django.views.generic import ListView, DetailView
from .models import Job
from django.views.generic import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy, reverse
from django.shortcuts import get_object_or_404, redirect
from django.core.exceptions import PermissionDenied
from .models import Job, Application
from .forms import ApplicationForm


class JobListView(ListView):
    model = Job
    template_name = "jobs/job_list.html"
    context_object_name = "jobs"

    def get_queryset(self):

        return Job.objects.filter(is_active=True)


class JobDetailView(DetailView):
    model = Job
    template_name = "jobs/job_detail.html"
    context_object_name = "job"

    def get_queryset(self):

        return Job.objects.filter(is_active=True)


class JobSeekerRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return (
            self.request.user.is_authenticated
            and self.request.user.role == "JOB_SEEKER"
        )


class ApplyForJobView(LoginRequiredMixin, JobSeekerRequiredMixin, CreateView):
    model = Application
    form_class = ApplicationForm
    template_name = "jobs/application_form.html"

    def dispatch(self, request, *args, **kwargs):
        self.job = get_object_or_404(Job, pk=self.kwargs["pk"])
        # چک کن کاربر قبلا درخواست داده یا نه
        if Application.objects.filter(job=self.job, applicant=request.user).exists():
            # اگر قبلا درخواست داده، به صفحه‌ی جزئیات شغل برگردان (می‌توانید پیام هم نمایش دهید)
            return redirect("job_detail", pk=self.job.pk)
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["job"] = self.job
        return context

    def form_valid(self, form):
        form.instance.applicant = self.request.user
        form.instance.job = self.job
        return super().form_valid(form)

    def get_success_url(self):
        # پس از موفقیت به داشبورد کارجو برو
        return reverse("jobseeker_dashboard")
