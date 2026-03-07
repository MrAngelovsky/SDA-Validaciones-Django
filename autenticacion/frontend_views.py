from django.shortcuts import render

def register_page(request):
    return render(request, 'autenticacion/register.html')

def login_page(request):
    return render(request, 'autenticacion/login.html')

def welcome_page(request):
    return render(request, 'autenticacion/welcome.html')
