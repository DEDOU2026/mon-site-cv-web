from django.contrib import admin

from .models import Competency, Experience, Language, Profile, Software, Strength


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("name", "email")
    fields = (
        "name",
        "title",
        "bio",
        "email",
        "email_secondary",
        "phone_primary",
        "footer_signature",
    )


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("company", "position", "start_date", "end_date")
    list_filter = ("company",)
    search_fields = ("company", "position")
    ordering = ("-start_date",)


@admin.register(Competency)
class CompetencyAdmin(admin.ModelAdmin):
    list_display = ("name", "sort_order")
    ordering = ("sort_order", "name")


@admin.register(Strength)
class StrengthAdmin(admin.ModelAdmin):
    list_display = ("name", "sort_order")
    ordering = ("sort_order", "name")


@admin.register(Software)
class SoftwareAdmin(admin.ModelAdmin):
    list_display = ("name", "sort_order")
    ordering = ("sort_order", "name")


@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ("name", "proficiency", "sort_order")
    ordering = ("sort_order", "name")
