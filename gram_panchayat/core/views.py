from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Service, Application, UserProfile
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import ServiceForm  # Create this if not already

# User registration
def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(user=user, role='user')  # default role
            messages.success(request, "Registration successful.")
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'core/register.html', {'form': form})

from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from .models import UserProfile

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)  # logs in the user

            # Get the role from UserProfile
            role = user.userprofile.role

            if role == 'user':
                return redirect('user_dashboard')
            elif role == 'staff':
                return redirect('staff_dashboard')
            elif role == 'officer':
                return redirect('officer_dashboard')
    else:
        form = AuthenticationForm()
    
    return render(request, 'core/login.html', {'form': form})


# Logout
def logout_view(request):
    logout(request)
    return redirect('login')

# User Dashboard
@login_required
def user_dashboard(request):
    services = Service.objects.all()
    return render(request, 'core/user_dashboard.html', {'services': services})

# Apply for a service
@login_required
def apply_service(request, service_id):
    service = get_object_or_404(Service, id=service_id)
    Application.objects.create(user=request.user, service=service)
    messages.success(request, "Application submitted successfully.")
    return redirect('application_status')

# View user's application status
@login_required
def application_status(request):
    applications = Application.objects.filter(user=request.user)
    return render(request, 'core/application_status.html', {'applications': applications})

# Staff Dashboard – review all applications
@login_required
def staff_dashboard(request):
    if request.user.userprofile.role != 'staff':
        return redirect('login')
    applications = Application.objects.all().order_by('-submitted_at')
    return render(request, 'core/staff_dashboard.html', {'applications': applications})

# Update application status
@login_required
def update_status(request, app_id):
    if request.user.userprofile.role != 'staff':
        return redirect('login')
    app = get_object_or_404(Application, id=app_id)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Application.STATUS_CHOICES):
            app.status = new_status
            app.save()
            messages.success(request, "Status updated.")
            return redirect('staff_dashboard')
    return render(request, 'core/update_status.html', {'app': app})

# Officer Dashboard
@login_required
def officer_dashboard(request):
    if request.user.userprofile.role != 'officer':
        return redirect('login')
    return render(request, 'core/officer_dashboard.html')

# Officer manages services
@login_required
def manage_services(request):
    if request.user.userprofile.role != 'officer':
        return redirect('login')
    if request.method == 'POST':
        form = ServiceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Service created.")
            return redirect('manage_services')
    else:
        form = ServiceForm()
    services = Service.objects.all()
    return render(request, 'core/manage_services.html', {'form': form, 'services': services})
