from django.db import models
from students.models import Student

class Course(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    credits = models.IntegerField()
    students = models.ManyToManyField(
        Student,
        related_name='courses',
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
