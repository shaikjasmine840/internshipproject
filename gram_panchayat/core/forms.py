from django import forms
from django.contrib.auth.models import User
from .models import Application, Service


class UserRegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['name', 'description']


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['service']
