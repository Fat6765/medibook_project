from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("schedules", "0002_disponibilite_constraint"),
    ]

    operations = [
        migrations.AlterModelOptions(
            name="disponibilite",
            options={"ordering": ["date", "heure_debut"]},
        ),
    ]
