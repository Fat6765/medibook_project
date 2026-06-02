from django.shortcuts import render

from doctors.models import Medecin, Specialite
from .models import AnalyseSymptome
from patients.models import ProfilPatient


SYMPTOM_KEYWORDS = {
    "cardiologie": ["coeur", "poitrine", "palpitation", "tension", "arythmie"],
    "dermatologie": ["peau", "bouton", "eczema", "allergie", "acne"],
    "pediatrie": ["enfant", "bebe", "nourrisson", "croissance", "vaccin"],
    "neurologie": ["migraine", "tete", "vertige", "convulsion", "epilepsie"],
    "ophtalmologie": ["oeil", "vision", "vue", "larmoiement", "cataracte"],
    "pneumologie": ["toux", "souffle", "asthme", "respiration", "dyspnee"],
}


def analyser_symptomes(request):
    resultat = None
    
    if request.method == "POST":
        texte = request.POST.get("texte_symptomes", "").strip()
        
        if not texte:
            return render(request, "ai_orientation/analyser.html", {"resultat": None, "error": "Veuillez entrer vos symptômes"})
        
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
        confiance = round((best_score / 5) * 100, 2) if best_score else 20.0
        patient = ProfilPatient.objects.order_by("id").first()

        if texte and specialite and patient:
            resultat = AnalyseSymptome.objects.create(
                patient=patient,
                texte_symptomes=texte,
                specialite_recommandee=specialite,
                score_confiance=confiance,
            )
            resultat.medecins_recommandes = (
                Medecin.objects.filter(specialite=specialite, statut_actif=True)
                .select_related("specialite")
                .order_by("nom", "prenom")
            )

    return render(request, "ai_orientation/analyser.html", {"resultat": resultat})

def historique_ia(request):
    analyses = AnalyseSymptome.objects.all().order_by('-cree_le')
    return render(request, 'historique.html', {'analyses': analyses})
