from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    courses = serializers.SerializerMethodField()
    grades = serializers.SerializerMethodField()

    class Meta:
        model = Student
        fields = ['id', 'first_name', 'last_name', 'email', 'created_at', 'courses', 'grades']

    def get_courses(self, obj):
        return list(obj.courses.values('id', 'name', 'credits'))

    def get_grades(self, obj):
        return list(obj.grades.values('id', 'course__name', 'score'))