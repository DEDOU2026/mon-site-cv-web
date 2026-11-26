from django.db import migrations


def update_duration(apps, schema_editor):
    Experience = apps.get_model("curriculum", "Experience")
    Experience.objects.filter(
        company="Optimum International",
        duration_note="7 ans",
    ).update(duration_note="4 ans")


def reverse_update_duration(apps, schema_editor):
    Experience = apps.get_model("curriculum", "Experience")
    Experience.objects.filter(
        company="Optimum International",
        duration_note="4 ans",
    ).update(duration_note="7 ans")


class Migration(migrations.Migration):
    dependencies = [
        ("curriculum", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(update_duration, reverse_update_duration),
    ]
