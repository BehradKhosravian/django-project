from django.contrib import admin
from .models import Category, Job
from .models import Category, Job, Application


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("job", "applicant", "applied_at")
    list_filter = ("job", "applicant")
    date_hierarchy = "applied_at"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "employer",
        "category",
        "job_type",
        "is_active",
        "created_at",
    )
    list_filter = ("is_active", "job_type", "category", "employer")
    search_fields = ("title", "description", "employer__username")
    list_editable = ("is_active",)
    date_hierarchy = "created_at"
