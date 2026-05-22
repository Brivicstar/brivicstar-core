from django.db import models
from django.conf import settings

class CourseEnrollment(models.Model):
    TIER_CHOICES = [
        ('BASIC_NVE', 'National Values Education'),
        ('BASIC_BVE', 'Basic Vocational Education'),
        ('SSS_EXAM_PREP', 'Senior Secondary Exam Mastery'),
        ('TEM_CERTIFICATION', 'Total Education Management Expert'),
    ]

    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    curriculum_tier = models.CharField(max_length=30, choices=TIER_CHOICES)
    academic_level = models.CharField(max_length=20, default="SSS 1")
    is_fully_paid = models.BooleanField(default=False)
    enrolled_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} enrolled in {self.curriculum_tier}"