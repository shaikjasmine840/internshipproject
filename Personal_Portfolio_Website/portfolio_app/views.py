# portfolio_app/views.py
from django.shortcuts import render
from .models import Project

def home(request):
    return render(request, 'portfolio_app/home.html')

def about(request):
    return render(request, 'portfolio_app/about.html')

def projects(request):
    projects = Project.objects.all()
    return render(request, 'portfolio_app/projects.html', {'projects': projects})

def contact(request):
    return render(request, 'portfolio_app/contact.html')

def resume(request):
    return render(request, 'portfolio_app/resume.html')

# Additional views can be added here for other sections like blog, skills, etc.
