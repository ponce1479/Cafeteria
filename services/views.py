from django.shortcuts import render
from .models import Services

def service(request):
    services = Services.objects.all()
    return render(request, "services/services.html", {"services": services})

# Create your views here.
