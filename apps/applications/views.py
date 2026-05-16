from django.contrib import messages
from django.shortcuts import redirect
from django.views.decorators.http import require_POST

from .forms import ApplicationForm


@require_POST
def submit_application(request):
    form = ApplicationForm(request.POST)

    if form.is_valid():
        form.save()
        messages.success(request, 'Заявка успешно отправлена.')
    else:
        messages.error(request, 'Проверьте данные в форме и попробуйте снова.')

    return redirect('/#contact')
