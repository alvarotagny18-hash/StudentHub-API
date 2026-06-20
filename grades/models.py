from django.db import models
from students.models import Student
from courses.models import Course

class Grade(models.Model):
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,  # si l'étudiant est supprimé, ses notes aussi
        related_name='grades'
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,  # si le cours est supprimé, ses notes aussi
        related_name='grades'
    )
    score = models.DecimalField(max_digits=4, decimal_places=2)  # ex: 15.50
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['student', 'course']  # un étudiant ne peut avoir qu'une seule note par cours

    def __str__(self):
        return f"{self.student} - {self.course} : {self.score}"
