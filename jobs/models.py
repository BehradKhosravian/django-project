from django.db import models
from django.conf import settings


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="نام دسته بندی")

    class Meta:
        verbose_name = "دسته بندی"
        verbose_name_plural = "دسته بندی ها"

    def __str__(self):
        return self.name


class Job(models.Model):
    class JobType(models.TextChoices):
        FULL_TIME = "FULL_TIME", "تمام وقت"
        PART_TIME = "PART_TIME", "پاره وقت"
        CONTRACT = "CONTRACT", "قراردادی / پروژه ای"
        INTERNSHIP = "INTERNSHIP", "کارآموزی"

    employer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="jobs",
        limit_choices_to={"role": "EMPLOYER"},
        verbose_name="کارفرما",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        related_name="jobs",
        verbose_name="دسته بندی",
    )
    title = models.CharField(max_length=255, verbose_name="عنوان شغلی")
    description = models.TextField(verbose_name="شرح شغل")
    location = models.CharField(max_length=150, verbose_name="موقعیت مکانی")
    job_type = models.CharField(
        max_length=20,
        choices=JobType.choices,
        default=JobType.FULL_TIME,
        verbose_name="نوع همکاری",
    )
    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name="حقوق (تومان)",
    )
    is_active = models.BooleanField(default=False, verbose_name="فعال/تایید شده")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="تاریخ بروزرسانی")

    class Meta:
        verbose_name = "شغل"
        verbose_name_plural = "شغل ها"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} - {self.employer.username}"


class Application(models.Model):
    job = models.ForeignKey(
        Job, on_delete=models.CASCADE, related_name="applications", verbose_name="شغل"
    )
    applicant = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="applications",
        limit_choices_to={"role": "JOB_SEEKER"},
        verbose_name="متقاضی",
    )
    resume = models.FileField(upload_to="resumes/", verbose_name="رزومه")
    cover_letter = models.TextField(blank=True, verbose_name="متن درخواست")
    applied_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ درخواست")

    class Meta:
        verbose_name = "درخواست"
        verbose_name_plural = "درخواست ها"
        constraints = [
            models.UniqueConstraint(
                fields=["job", "applicant"], name="unique_application"
            )
        ]

    def __str__(self):
        return f"{self.applicant.username} for {self.job.title}"
