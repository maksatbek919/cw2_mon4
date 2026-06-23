# from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
from config.models import CompanyInfo, Service

def home_view(request):
    company = CompanyInfo.objects.first()
    # Выводим на главную первые 3 услуги
    services = Service.objects.all()[:3]
    context = {
        'company': company,
        'services': services
    }
    return render(request, 'index.html', context)

def about_view(request):
    company = CompanyInfo.objects.first()
    return render(request, 'about.html', {'company': company})

def services_view(request):
    company = CompanyInfo.objects.first()
    services = Service.objects.all()
    context = {
        'company': company,
        'services': services
    }
    return render(request, 'services.html', context)

def contact_view(request):
    company = CompanyInfo.objects.first()
    return render(request, 'contact.html', {'company': company})