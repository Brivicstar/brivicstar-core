from django.db import models

class VocationalCourse(models.Model):
    VOCATION_CHOICES = [
        ('PHONE_REPAIR', 'Smart Phone Repairs'),
        ('PLUMBING', 'Modern Plumbing & Hydraulics'),
        ('CATERING', 'Catering & Pastry Arts'),
        ('TAILORING', 'Fashion Design & Tailoring'),
        ('VULCANIZING', 'Digital Vulcanizing & Alignment'),
    ]

    title = models.CharField(max_length=100, choices=VOCATION_CHOICES)
    difficulty_level = models.CharField(max_length=20, default="Beginner")
    total_modules = models.IntegerField(default=5)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.get_title_display()} ({self.difficulty_level})"