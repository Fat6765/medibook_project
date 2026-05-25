from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("appointments", "0001_initial"),
        ("schedules", "0001_initial"),
    ]

    operations = [
        migrations.AddConstraint(
            model_name="rendezvous",
            constraint=models.UniqueConstraint(
                fields=("medecin", "date", "heure"),
                name="unique_rendezvous_medecin_creneau",
            ),
        ),
    ]
