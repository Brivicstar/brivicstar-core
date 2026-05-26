from rest_framework import serializers
from .models import InstitutionalAudit

class InstitutionalAuditSerializer(serializers.ModelSerializer):
    class Meta:
        model = InstitutionalAudit
        fields = ['id', 'school_name', 'school_level', 'safety_compliance_score', 'fee_system_type', 'created_at']
        
    def create(self, validated_data):
        from django.contrib.auth import get_user_model
        User = get_user_model()
        admin_user = User.objects.filter(is_superuser=True).first()
        validated_data['proprietor'] = admin_user
        return super().create(validated_data)