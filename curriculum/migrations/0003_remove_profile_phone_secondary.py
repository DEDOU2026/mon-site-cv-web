from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("curriculum", "0002_update_optimum_duration"),
    ]

    operations = [
        migrations.RemoveField(
            model_name="profile",
            name="phone_secondary",
        ),
    ]
