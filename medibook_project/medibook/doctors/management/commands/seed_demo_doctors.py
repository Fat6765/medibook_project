from django.core.management.base import BaseCommand

from doctors.models import Medecin, Specialite


class Command(BaseCommand):
    help = "Create demo specialites and medecins for local development."

    def handle(self, *args, **options):
        demo_data = {
            "Cardiologie": [
                {
                    "nom": "Benali",
                    "prenom": "Sara",
                    "email": "sara.benali@medibook.local",
                    "telephone_professionnel": "0601000001",
                    "adresse_cabinet": "Clinique Atlas, Rue Hassan II, Casablanca",
                },
                {
                    "nom": "El Amrani",
                    "prenom": "Youssef",
                    "email": "youssef.elamrani@medibook.local",
                    "telephone_professionnel": "0601000002",
                    "adresse_cabinet": "Centre Medico-Chirurgical, Rabat",
                },
            ],
            "Dermatologie": [
                {
                    "nom": "Berrada",
                    "prenom": "Imane",
                    "email": "imane.berrada@medibook.local",
                    "telephone_professionnel": "0601000003",
                    "adresse_cabinet": "Cabinet Agdal, Rabat",
                }
            ],
            "Pediatrie": [
                {
                    "nom": "Alaoui",
                    "prenom": "Nabil",
                    "email": "nabil.alaoui@medibook.local",
                    "telephone_professionnel": "0601000004",
                    "adresse_cabinet": "Polyclinique Al Qods, Casablanca",
                }
            ],
            "Neurologie": [
                {
                    "nom": "Chafik",
                    "prenom": "Meriem",
                    "email": "meriem.chafik@medibook.local",
                    "telephone_professionnel": "0601000005",
                    "adresse_cabinet": "Hopital Prive, Marrakech",
                }
            ],
            "Ophtalmologie": [
                {
                    "nom": "Idrissi",
                    "prenom": "Hamza",
                    "email": "hamza.idrissi@medibook.local",
                    "telephone_professionnel": "0601000006",
                    "adresse_cabinet": "Centre Vision, Tanger",
                }
            ],
            "Pneumologie": [
                {
                    "nom": "Lahlou",
                    "prenom": "Nadia",
                    "email": "nadia.lahlou@medibook.local",
                    "telephone_professionnel": "0601000007",
                    "adresse_cabinet": "Cabinet Respiratoire, Agadir",
                }
            ],
        }

        created_specialites = 0
        created_medecins = 0

        for specialite_name, medecins in demo_data.items():
            specialite, created = Specialite.objects.get_or_create(
                name=specialite_name,
                defaults={"description": f"Specialite de demonstration: {specialite_name}"},
            )
            if created:
                created_specialites += 1

            for medecin_data in medecins:
                _, medecin_created = Medecin.objects.update_or_create(
                    email=medecin_data["email"],
                    defaults={
                        **medecin_data,
                        "specialite": specialite,
                        "statut_actif": True,
                    },
                )
                if medecin_created:
                    created_medecins += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Demo data ready: {created_specialites} specialites and {created_medecins} medecins created."
            )
        )
