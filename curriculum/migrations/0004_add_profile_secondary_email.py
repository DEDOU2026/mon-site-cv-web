from django.db import migrations, models


def set_secondary_email(apps, schema_editor):
    Profile = apps.get_model("curriculum", "Profile")
    Profile.objects.update(email_secondary="motiongraphic08@gmail.com")


class Migration(migrations.Migration):
    dependencies = [
        ("curriculum", "0003_remove_profile_phone_secondary"),
    ]

    operations = [
        migrations.AddField(
            model_name="profile",
            name="email_secondary",
            field=models.EmailField(blank=True, max_length=254),
        ),
        migrations.RunPython(set_secondary_email, migrations.RunPython.noop),
    ]
