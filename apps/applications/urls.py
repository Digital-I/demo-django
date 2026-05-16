from django.urls import path

from .views import submit_application


app_name = 'applications'

urlpatterns = [
    path('submit/', submit_application, name='submit'),
]
