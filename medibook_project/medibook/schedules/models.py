from django.db import models
from doctors.models import Medecin

# Entité Disponibilité pour un créneau précis
class Disponibilite(models.Model):
    medecin = models.ForeignKey(Medecin, on_delete=models.CASCADE, related_name='disponibilites')
    date = models.DateField()
    heure_debut = models.TimeField()
    heure_fin = models.TimeField()
    est_reserve = models.BooleanField(default=False)

    class Meta:
        ordering = ["date", "heure_debut"]
        constraints = [
            models.UniqueConstraint(
                fields=["medecin", "date", "heure_debut"],
                name="unique_disponibilite_medecin_creneau",
            )
        ]

    def __str__(self):
        statut = "Réservé" if self.est_reserve else "Libre"
        return f"Dr. {self.medecin.nom} - {self.date} ({self.heure_debut} - {self.heure_fin}) [{statut}]"

# Entité Créneau horaire précis généré automatiquement ou manuellement
class Creneau(models.Model):
    disponibilite = models.ForeignKey(Disponibilite, on_delete=models.CASCADE, related_name='creneaux')
    date = models.DateField()
    heure_debut = models.TimeField()
    heure_fin = models.TimeField()
    is_reserve = models.BooleanField(default=False)

    class Meta:
        verbose_name_plural = "Créneaux"

    def __str__(self):
        return f"{self.date} | {self.heure_debut} - {self.heure_fin}"