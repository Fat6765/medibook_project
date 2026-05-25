from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("appointments", "0002_rendezvous_constraints"),
    ]

    operations = [
        migrations.AlterModelOptions(
            name="rendezvous",
            options={"ordering": ["date", "heure"]},
        ),
    ]
