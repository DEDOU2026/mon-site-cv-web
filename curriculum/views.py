from django.shortcuts import render

from .models import Competency, Experience, Language, Profile, Software, Strength


def home(request):
    context = {
        "profile": Profile.objects.first(),
        "experiences": Experience.objects.all(),
        "competencies": Competency.objects.all(),
        "strengths": Strength.objects.all(),
        "software": Software.objects.all(),
        "languages": Language.objects.all(),
    }
    return render(request, "curriculum/home.html", context)
