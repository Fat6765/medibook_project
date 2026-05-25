from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("schedules", "0001_initial"),
    ]

    operations = [
        migrations.AddConstraint(
            model_name="disponibilite",
            constraint=models.UniqueConstraint(
                fields=("medecin", "date", "heure_debut"),
                name="unique_disponibilite_medecin_creneau",
            ),
        ),
    ]
