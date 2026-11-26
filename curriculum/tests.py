from django.test import TestCase
from django.urls import reverse

from .models import Competency, Experience, Language, Profile, Software, Strength


class CurriculumHomeTests(TestCase):
    def test_homepage_renders_seeded_cv_content(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "BITTI Dedou Romaric")
        self.assertContains(response, "Optimum International")
        self.assertContains(response, "4 ans")
        self.assertNotContains(response, "7 ans")
        self.assertContains(response, "Fondation ONG Art-monde")
        self.assertContains(response, "Adobe Photoshop")
        self.assertContains(response, "dedouromaricbitti2023@gmail.com")
        self.assertContains(response, "motiongraphic08@gmail.com")
        self.assertContains(response, "tel:+2250758416252")
        self.assertEqual(Profile.objects.count(), 1)
        self.assertEqual(Experience.objects.count(), 2)
        self.assertGreaterEqual(Competency.objects.count(), 1)
        self.assertGreaterEqual(Strength.objects.count(), 1)
        self.assertGreaterEqual(Software.objects.count(), 1)
        self.assertEqual(Language.objects.count(), 2)

    def test_admin_is_not_publicly_accessible(self):
        response = self.client.get("/gestion/")

        self.assertEqual(response.status_code, 302)
        self.assertIn("/gestion/login/", response["Location"])
