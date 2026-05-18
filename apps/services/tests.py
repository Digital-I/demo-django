from django.test import TestCase

from .models import Service


class ServiceModelTests(TestCase):
    def test_str_returns_title(self):
        service = Service.objects.create(
            title='Web разработка',
            description='Создание сайтов и веб-приложений',
            order=2,
        )

        self.assertEqual(str(service), 'Web разработка')

    def test_services_are_ordered_by_order_then_title(self):
        second = Service.objects.create(
            title='Backend системы',
            description='API и бизнес-логика',
            order=2,
        )
        first = Service.objects.create(
            title='UI / UX дизайн',
            description='Проектирование интерфейсов',
            order=1,
        )
        third = Service.objects.create(
            title='Поддержка',
            description='Сопровождение проектов',
            order=2,
        )

        self.assertEqual(list(Service.objects.all()), [first, second, third])
