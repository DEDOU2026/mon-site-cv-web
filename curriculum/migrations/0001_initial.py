from django.db import migrations, models


def add_cv_content(apps, schema_editor):
    Profile = apps.get_model("curriculum", "Profile")
    Experience = apps.get_model("curriculum", "Experience")
    Competency = apps.get_model("curriculum", "Competency")
    Strength = apps.get_model("curriculum", "Strength")
    Software = apps.get_model("curriculum", "Software")
    Language = apps.get_model("curriculum", "Language")

    Profile.objects.create(
        name="BITTI Dedou Romaric",
        title="Créatif digital · Graphiste · Monteur vidéo",
        bio=(
            "Amoureux du travail bien fait, je recherche la performance dans la "
            "digitalisation et la communication audiovisuelle. Fort de 10 années "
            "d’expérience professionnelle, je souhaite faire valoir mes compétences "
            "et continuer à grandir dans le domaine créatif."
        ),
        email="dedouromaricbitti2023@gmail.com",
        phone_primary="07 58 41 62 52",
        phone_secondary="",
        footer_signature="BDR",
    )

    Experience.objects.bulk_create(
        [
            Experience(
                company="Optimum International",
                position="Employé · Infographie & montage vidéo",
                start_date="2019-12-10",
                end_date="2024-09-10",
                duration_note="7 ans",
                responsibilities=[
                    "Création d’articles et de plaquettes en infographie.",
                    "Montage vidéo de tous types d’événements.",
                ],
                sort_order=0,
            ),
            Experience(
                company="Fondation ONG Art-monde",
                position="Employé · Graphisme & audiovisuel",
                start_date="2016-06-20",
                end_date="2018-09-17",
                duration_note="3 ans",
                responsibilities=[
                    "Formation pratique en graphisme au sein de la fondation.",
                    "Création de livrets et de brochures.",
                    "Montage vidéo événementiel pour ATVAC (Atelier Vacances).",
                    "Création d’articles et de plaquettes pour la BINA (Biennale Internationale des Arts Naïfs d’Abidjan).",
                    "Maintenance informatique : logiciels et matériel.",
                ],
                sort_order=1,
            ),
        ]
    )

    for order, name in enumerate(
        [
            "Manipulation et retouche d’image",
            "Communication audiovisuelle",
            "Web design et animation 2D",
            "Formation en 3D architecture",
            "Montage vidéo : clips, publicités et événements",
            "Maintenance des systèmes d’exploitation et informatique",
            "Community management et gestion de pages Facebook",
        ]
    ):
        Competency.objects.create(name=name, sort_order=order)

    for order, name in enumerate(
        [
            "Travail en équipe",
            "Disponible",
            "Facilité d’intégration",
            "Esprit d’équipe",
            "Capacité à travailler sous pression",
            "Dynamique",
        ]
    ):
        Strength.objects.create(name=name, sort_order=order)

    for order, name in enumerate(
        [
            "Adobe After Effects",
            "Adobe Premiere Pro",
            "Adobe Photoshop",
            "Adobe Illustrator",
            "Cinema 4D",
            "Adobe Muse",
            "CorelDRAW",
            "Adobe Animate 2D",
            "Adobe InDesign",
            "Adobe Dreamweaver",
            "Python",
            "WordPress",
        ]
    ):
        Software.objects.create(name=name, sort_order=order)

    Language.objects.bulk_create(
        [
            Language(name="Français", proficiency="Courant", sort_order=0),
            Language(name="Anglais", proficiency="Informatique", sort_order=1),
        ]
    )


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Competency",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=180)),
                ("sort_order", models.PositiveSmallIntegerField(default=0)),
            ],
            options={
                "verbose_name": "compétence",
                "verbose_name_plural": "compétences",
                "ordering": ["sort_order", "name"],
            },
        ),
        migrations.CreateModel(
            name="Experience",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("company", models.CharField(max_length=160)),
                ("position", models.CharField(max_length=120)),
                ("start_date", models.DateField()),
                ("end_date", models.DateField()),
                ("duration_note", models.CharField(blank=True, max_length=40)),
                ("responsibilities", models.JSONField(default=list)),
                ("sort_order", models.PositiveSmallIntegerField(default=0)),
            ],
            options={
                "verbose_name": "expérience professionnelle",
                "verbose_name_plural": "expériences professionnelles",
                "ordering": ["-start_date", "sort_order"],
            },
        ),
        migrations.CreateModel(
            name="Language",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=80)),
                ("proficiency", models.CharField(blank=True, max_length=80)),
                ("sort_order", models.PositiveSmallIntegerField(default=0)),
            ],
            options={
                "verbose_name": "langue",
                "verbose_name_plural": "langues",
                "ordering": ["sort_order", "name"],
            },
        ),
        migrations.CreateModel(
            name="Profile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120)),
                ("title", models.CharField(max_length=160)),
                ("bio", models.TextField()),
                ("email", models.EmailField(max_length=254)),
                ("phone_primary", models.CharField(max_length=40)),
                ("phone_secondary", models.CharField(max_length=40)),
                ("footer_signature", models.CharField(default="BDR", max_length=120)),
            ],
            options={"verbose_name": "profil", "verbose_name_plural": "profil"},
        ),
        migrations.CreateModel(
            name="Software",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120)),
                ("sort_order", models.PositiveSmallIntegerField(default=0)),
            ],
            options={
                "verbose_name": "logiciel",
                "verbose_name_plural": "logiciels",
                "ordering": ["sort_order", "name"],
            },
        ),
        migrations.CreateModel(
            name="Strength",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120)),
                ("sort_order", models.PositiveSmallIntegerField(default=0)),
            ],
            options={
                "verbose_name": "atout",
                "verbose_name_plural": "atouts",
                "ordering": ["sort_order", "name"],
            },
        ),
        migrations.RunPython(add_cv_content, migrations.RunPython.noop),
    ]
