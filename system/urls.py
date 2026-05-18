from django.contrib import admin
from django.urls import include, path

from apps.core.views import home


urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('applications/', include('apps.applications.urls')),
]
