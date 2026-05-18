from django.shortcuts import render

from apps.applications.forms import ApplicationForm


def home(request):
    return render(request, 'home.html', {
        'application_form': ApplicationForm(),
    })
