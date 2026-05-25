from django.shortcuts import render

from doctors.models import Specialite
from .models import AnalyseSymptome
from patients.models import ProfilPatient


SYMPTOM_KEYWORDS = {
    "cardiologie": ["coeur", "poitrine", "palpitation", "tension"],
    "dermatologie": ["peau", "bouton", "eczema", "allergie"],
    "pediatrie": ["enfant", "bebe", "nourrisson", "croissance"],
    "neurologie": ["migraine", "tete", "vertige", "convulsion"],
    "ophtalmologie": ["oeil", "vision", "vue", "larmoiement"],
}


def analyser_symptomes(request):
    resultat = None

    if request.method == "POST":
        texte = request.POST.get("texte_symptomes", "").strip()
        specialites = {spec.name.lower(): spec for spec in Specialite.objects.all()}

        best_name = None
        best_score = 0
        texte_normalise = texte.lower()
        for specialite_name, keywords in SYMPTOM_KEYWORDS.items():
            score = sum(keyword in texte_normalise for keyword in keywords)
            if score > best_score and specialite_name in specialites:
                best_name = specialite_name
                best_score = score

        specialite = specialites.get(best_name) if best_name else Specialite.objects.first()
        confiance = round((best_score / 4) * 100, 2) if best_score else 25.0
        patient = ProfilPatient.objects.order_by("id").first()

        if texte and specialite:
            resultat = AnalyseSymptome.objects.create(
                patient=patient,
                texte_symptomes=texte,
                specialite_recommandee=specialite,
                score_confiance=confiance,
            )

    return render(request, "ai_orientation/analyser.html", {"resultat": resultat})

def historique_ia(request):
    analyses = AnalyseSymptome.objects.all().order_by('-cree_le')
    return render(request, 'historique.html', {'analyses': analyses})
