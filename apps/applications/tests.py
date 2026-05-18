from django.contrib.messages import get_messages
from django.test import TestCase
from django.urls import reverse

from .forms import ApplicationForm
from .models import Application


class ApplicationModelTests(TestCase):
    def test_str_contains_name_and_contact(self):
        application = Application.objects.create(
            name='Анна',
            contact='anna@example.com',
            message='Нужен сайт для студии',
        )

        self.assertEqual(str(application), 'Анна - anna@example.com')

    def test_status_is_new_by_default(self):
        application = Application.objects.create(
            name='Иван',
            contact='+7 999 123-45-67',
            message='Нужно разработать backend сервис',
        )

        self.assertEqual(application.status, Application.STATUS_NEW)


class ApplicationFormTests(TestCase):
    def test_form_accepts_email_contact(self):
        form = ApplicationForm(data={
            'name': 'Анна',
            'contact': 'anna@example.com',
            'message': 'Нужен сайт для студии',
        })

        self.assertTrue(form.is_valid())

    def test_form_accepts_phone_contact(self):
        form = ApplicationForm(data={
            'name': 'Иван',
            'contact': '+7 (999) 123-45-67',
            'message': 'Нужно разработать backend сервис',
        })

        self.assertTrue(form.is_valid())

    def test_form_rejects_short_name(self):
        form = ApplicationForm(data={
            'name': 'А',
            'contact': 'anna@example.com',
            'message': 'Нужен сайт для студии',
        })

        self.assertFalse(form.is_valid())
        self.assertIn('name', form.errors)

    def test_form_rejects_invalid_contact(self):
        form = ApplicationForm(data={
            'name': 'Анна',
            'contact': 'not-a-contact',
            'message': 'Нужен сайт для студии',
        })

        self.assertFalse(form.is_valid())
        self.assertIn('contact', form.errors)

    def test_form_rejects_short_message(self):
        form = ApplicationForm(data={
            'name': 'Анна',
            'contact': 'anna@example.com',
            'message': 'Коротко',
        })

        self.assertFalse(form.is_valid())
        self.assertIn('message', form.errors)


class SubmitApplicationViewTests(TestCase):
    def test_submit_requires_post(self):
        response = self.client.get(reverse('applications:submit'))

        self.assertEqual(response.status_code, 405)
        self.assertEqual(Application.objects.count(), 0)

    def test_valid_submission_creates_application_and_redirects_to_contact(self):
        response = self.client.post(reverse('applications:submit'), data={
            'name': 'Анна',
            'contact': 'anna@example.com',
            'message': 'Нужен сайт для студии',
        })

        self.assertRedirects(response, '/#contact', fetch_redirect_response=False)
        self.assertEqual(Application.objects.count(), 1)

        application = Application.objects.get()
        self.assertEqual(application.name, 'Анна')
        self.assertEqual(application.contact, 'anna@example.com')
        self.assertEqual(application.message, 'Нужен сайт для студии')

        messages = [message.message for message in get_messages(response.wsgi_request)]
        self.assertIn('Заявка успешно отправлена.', messages)

    def test_invalid_submission_does_not_create_application(self):
        response = self.client.post(reverse('applications:submit'), data={
            'name': 'А',
            'contact': 'bad-contact',
            'message': 'Коротко',
        })

        self.assertRedirects(response, '/#contact', fetch_redirect_response=False)
        self.assertEqual(Application.objects.count(), 0)

        messages = [message.message for message in get_messages(response.wsgi_request)]
        self.assertIn('Проверьте данные в форме и попробуйте снова.', messages)
