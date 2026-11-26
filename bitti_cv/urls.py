from django.contrib import admin
from django.urls import path

from curriculum.views import home


urlpatterns = [
    path("gestion/", admin.site.urls),
    path("", home, name="home"),
]
