from django.shortcuts import redirect
from django.views.generic import CreateView
from django.contrib.auth import login
from .models import User
from .forms import JobSeekerSignUpForm, EmployerSignUpForm

class JobSeekerSignUpView(CreateView):
    model = User
    form_class = JobSeekerSignUpForm
    template_name = 'registration/signup_form.html'

    def get_context_data(self, **kwargs):
        kwargs['user_type'] = 'Job Seeker'
        return super().get_context_data(**kwargs)

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        # return redirect('jobseeker_dashboard') # بعدا این آدرس را خواهیم ساخت
        return redirect('/') # فعلا به صفحه اصلی ریدایرکت 
    

    
class EmployerSignUpView(CreateView):
    model = User
    form_class = EmployerSignUpForm
    template_name = 'registration/signup_form.html'

    def get_context_data(self, **kwargs):
        kwargs['user_type'] = 'Employer'
        return super().get_context_data(**kwargs)

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        # return redirect('employer_dashboard') # بعدا این آدرس را خواهیم ساخت
        return redirect('/') # فعلا به صفحه اصلی ریدایرکت می‌کنیم