from django.contrib import admin
from .models import Disponibilite, Creneau

@admin.register(Disponibilite)
class DisponibiliteAdmin(admin.ModelAdmin):
    list_display = ('id', 'medecin', 'date', 'heure_debut', 'heure_fin', 'est_reserve')
    list_filter = ('date', 'est_reserve', 'medecin')

@admin.register(Creneau)
class CreneauAdmin(admin.ModelAdmin):
    list_display = ('id', 'disponibilite', 'date', 'heure_debut', 'heure_fin', 'is_reserve')
    list_filter = ('date', 'is_reserve')