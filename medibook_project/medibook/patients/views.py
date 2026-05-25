from django.shortcuts import get_object_or_404, render

from .models import ProfilPatient


def patient_list(request):
    patients = ProfilPatient.objects.all().order_by("nom", "prenom")
    return render(request, "patients/liste.html", {"patients": patients})


def patient_detail(request, patient_id):
    patient = get_object_or_404(ProfilPatient, pk=patient_id)
    historique = patient.rendez_vous.select_related("medecin", "specialite").order_by(
        "-date", "-heure"
    )
    return render(
        request,
        "patients/detail.html",
        {"patient": patient, "historique": historique},
    )
