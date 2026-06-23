# from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
from config.models import CompanyInfo, Service

def home_view(request):
    company = CompanyInfo.objects.first()
    # Передаем первые 3 машины на главную
    services = Service.objects.all()[:3]
    return render(request, 'index.html', {'company': company, 'services': services})

def catalog_view(request):
    company = CompanyInfo.objects.first()
    # Передаем весь каталог машин
    services = Service.objects.all()
    return render(request, 'catalog.html', {'company': company, 'services': services})