from django.urls import path
from .views import LeadCaptureAuditView

urlpatterns = [
    path('submit-audit/', LeadCaptureAuditView.as_view(), name='submit-audit'),
]