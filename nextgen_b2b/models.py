from django.db import models
from django.conf import settings

class InstitutionalAudit(models.Model):
    proprietor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    school_name = models.CharField(max_length=255)
    school_level = models.CharField(max_length=50, default="Primary & Secondary")
    safety_compliance_score = models.IntegerField(default=0) # Rated out of 10-point checklist
    fee_system_type = models.CharField(max_length=100, default="Manual Ledger")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Audit for {self.school_name}"
