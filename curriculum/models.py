from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=120)
    title = models.CharField(max_length=160)
    bio = models.TextField()
    email = models.EmailField()
    email_secondary = models.EmailField(blank=True)
    phone_primary = models.CharField(max_length=40)
    footer_signature = models.CharField(max_length=120, default="BDR")

    class Meta:
        verbose_name = "profil"
        verbose_name_plural = "profil"

    def __str__(self):
        return self.name


class Experience(models.Model):
    company = models.CharField(max_length=160)
    position = models.CharField(max_length=120)
    start_date = models.DateField()
    end_date = models.DateField()
    duration_note = models.CharField(max_length=40, blank=True)
    responsibilities = models.JSONField(default=list)
    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["-start_date", "sort_order"]
        verbose_name = "expérience professionnelle"
        verbose_name_plural = "expériences professionnelles"

    def __str__(self):
        return f"{self.company} — {self.position}"


class Competency(models.Model):
    name = models.CharField(max_length=180)
    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]
        verbose_name = "compétence"
        verbose_name_plural = "compétences"

    def __str__(self):
        return self.name


class Strength(models.Model):
    name = models.CharField(max_length=120)
    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]
        verbose_name = "atout"
        verbose_name_plural = "atouts"

    def __str__(self):
        return self.name


class Software(models.Model):
    name = models.CharField(max_length=120)
    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]
        verbose_name = "logiciel"
        verbose_name_plural = "logiciels"

    def __str__(self):
        return self.name


class Language(models.Model):
    name = models.CharField(max_length=80)
    proficiency = models.CharField(max_length=80, blank=True)
    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]
        verbose_name = "langue"
        verbose_name_plural = "langues"

    def __str__(self):
        return self.name
