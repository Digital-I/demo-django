from django import forms
from django.core.exceptions import ValidationError
from django.core.validators import validate_email

from .models import Application


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ('name', 'contact', 'message')
        labels = {
            'name': 'Имя',
            'contact': 'Email или телефон',
            'message': 'Сообщение',
        }
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Ваше имя',
            }),
            'contact': forms.TextInput(attrs={
                'placeholder': 'Email или телефон',
            }),
            'message': forms.Textarea(attrs={
                'placeholder': 'Опишите, какая услуга вам нужна',
                'rows': 5,
            }),
        }

    def clean_name(self):
        name = self.cleaned_data['name'].strip()
        if len(name) < 2:
            raise forms.ValidationError('Введите имя длиной не менее 2 символов.')
        return name

    def clean_contact(self):
        contact = self.cleaned_data['contact'].strip()

        try:
            validate_email(contact)
        except ValidationError:
            phone_chars = contact.replace('+', '').replace('-', '').replace(' ', '').replace('(', '').replace(')', '')
            if not phone_chars.isdigit() or len(phone_chars) < 7:
                raise forms.ValidationError('Введите корректный email или телефон.')

        return contact

    def clean_message(self):
        message = self.cleaned_data['message'].strip()
        if len(message) < 10:
            raise forms.ValidationError('Введите сообщение длиной не менее 10 символов.')
        return message
