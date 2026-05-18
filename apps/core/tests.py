from django.test import TestCase
from django.urls import reverse

from apps.applications.forms import ApplicationForm


class HomeViewTests(TestCase):
    def test_home_page_renders_copy_page_template(self):
        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'copy_page.html')

    def test_home_page_contains_application_form(self):
        response = self.client.get(reverse('home'))

        self.assertIsInstance(response.context['application_form'], ApplicationForm)
        self.assertContains(response, 'Nexora Studio')
        self.assertContains(response, 'Digital решения для роста бизнеса')
        self.assertContains(response, 'Оставить заявку')
