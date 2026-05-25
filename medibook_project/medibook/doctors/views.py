from django.shortcuts import render, get_object_or_404
from .models import Medecin, Specialite

def medecin_list(request):
    medecins = Medecin.objects.filter(statut_actif=True).select_related("specialite")
    return render(request, "medecin_list.html", {"medecins": medecins})

def medecin_detail(request, id):
    medecin = get_object_or_404(Medecin, id=id)
    return render(request, "medecin_detail.html", {"medecin": medecin})

def specialite_list(request):
    specialites = Specialite.objects.all()
    return render(request, 'doctors/specialite_list.html', {'specialites': specialites})

def specialite_detail(request, id):
    specialite = get_object_or_404(Specialite, id=id)
    medecins = specialite.medecins.filter(statut_actif=True)
    return render(request, 'doctors/specialite_detail.html', {
        'specialite': specialite,
        'medecins': medecins
    })
