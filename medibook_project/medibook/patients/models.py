from django.db import models

class ProfilPatient(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telephone = models.CharField(max_length=20)
    date_de_naissance = models.DateField()

    def __str__(self):
        return f"{self.nom} {self.prenom}"
# Create your models here.
