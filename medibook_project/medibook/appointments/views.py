from datetime import date as current_date

from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from notifications.models import Notification
from patients.models import ProfilPatient
from schedules.models import Disponibilite

from .forms import RendezVousForm, RendezVousUpdateForm
from .models import RendezVous


def get_current_patient():
    """Get or create the current patient for booking"""
    patient = ProfilPatient.objects.order_by("id").first()
    if patient:
        return patient
    # Create a default patient if none exists
    return ProfilPatient.objects.create(
        nom="Patient",
        prenom="Demo",
        email="patient.demo@medibook.local",
        telephone="0600000000",
        date_de_naissance=current_date(1990, 1, 1),
    )


def sync_slot_status(rendez_vous, reserve):
    Disponibilite.objects.filter(
        medecin=rendez_vous.medecin,
        date=rendez_vous.date,
        heure_debut=rendez_vous.heure,
    ).update(est_reserve=reserve)


def create_notification(rendez_vous, message, notification_type="email"):
    Notification.objects.create(
        rendez_vous=rendez_vous,
        type_notification=notification_type,
        message=message,
    )

def reserver_rendezvous(request):
    patient_connecte = get_current_patient()

    if request.method == "POST":
        form = RendezVousForm(request.POST)
        if form.is_valid():
            rendez_vous = form.save(commit=False)
            rendez_vous.patient = patient_connecte
            rendez_vous.save()
            sync_slot_status(rendez_vous, True)
            create_notification(
                rendez_vous,
                "Votre rendez-vous a bien ete enregistre sur MediBook.",
            )
            messages.success(request, "Le rendez-vous a ete reserve avec succes.")
            return redirect("liste_rendezvous")
    else:
        form = RendezVousForm()

    return render(
        request,
        "appointments/reserver.html",
        {"form": form, "patient": patient_connecte},
    )


def liste_rendezvous(request):
    patient = get_current_patient()
    rendez_vous = patient.rendez_vous.select_related("medecin", "specialite").order_by(
        "-date", "-heure"
    )
    total_rdv = rendez_vous.count()
    rdv_en_attente = rendez_vous.filter(statut="en_attente").count()
    rdv_confirmes = rendez_vous.filter(statut="confirme").count()
    prochain_rdv = rendez_vous.filter(statut__in=["en_attente", "confirme"]).order_by(
        "date", "heure"
    ).first()
    return render(
        request,
        "appointments/liste.html",
        {
            "rendez_vous": rendez_vous,
            "patient": patient,
            "total_rdv": total_rdv,
            "rdv_en_attente": rdv_en_attente,
            "rdv_confirmes": rdv_confirmes,
            "prochain_rdv": prochain_rdv,
        },
    )


def modifier_rendezvous(request, rendezvous_id):
    rendez_vous = get_object_or_404(RendezVous, pk=rendezvous_id)
    old_medecin = rendez_vous.medecin
    old_date = rendez_vous.date
    old_heure = rendez_vous.heure

    if request.method == "POST":
        form = RendezVousUpdateForm(request.POST, instance=rendez_vous)
        if form.is_valid():
            rendez_vous = form.save()
            Disponibilite.objects.filter(
                medecin=old_medecin,
                date=old_date,
                heure_debut=old_heure,
            ).update(est_reserve=False)
            sync_slot_status(rendez_vous, True)
            create_notification(
                rendez_vous,
                "Votre rendez-vous a ete modifie avec succes.",
            )
            messages.success(request, "Le rendez-vous a ete modifie.")
            return redirect("liste_rendezvous")
    else:
        form = RendezVousUpdateForm(instance=rendez_vous)

    return render(
        request,
        "appointments/modifier.html",
        {"form": form, "rendez_vous": rendez_vous},
    )


def annuler_rendezvous(request, rendezvous_id):
    rendez_vous = get_object_or_404(RendezVous, pk=rendezvous_id)
    if request.method == "POST":
        rendez_vous.statut = "annule"
        rendez_vous.save(update_fields=["statut"])
        sync_slot_status(rendez_vous, False)
        create_notification(
            rendez_vous,
            "Votre rendez-vous a ete annule. Vous pouvez reserver un nouveau creneau.",
        )
        messages.success(request, "Le rendez-vous a ete annule.")
        return redirect("liste_rendezvous")

    return render(
        request,
        "appointments/annuler.html",
        {"rendez_vous": rendez_vous},
    )
