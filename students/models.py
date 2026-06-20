from django.db import models

class Student(models.Model):
    # Les champs = les colonnes de la table
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)  # unique=True = pas deux étudiants avec le même email
    created_at = models.DateTimeField(auto_now_add=True)  # rempli automatiquement à la création

    def __str__(self):
        # Ce qui s'affiche quand on affiche un objet Student
        return f"{self.first_name} {self.last_name}"
