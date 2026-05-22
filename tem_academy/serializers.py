from rest_framework import serializers
from .models import CourseEnrollment

class AcademyEnrollmentSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.full_name', read_only=True)
    student_email = serializers.CharField(source='student.email', read_only=True)

    class Meta:
        model = CourseEnrollment
        fields = ['id', 'student_name', 'student_email', 'curriculum_tier', 'academic_level', 'is_fully_paid', 'enrolled_at']