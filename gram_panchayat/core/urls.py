from django.urls import path
from . import views

urlpatterns = [
    # User Authentication
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # User Dashboard and Service Application
    path('dashboard/', views.user_dashboard, name='user_dashboard'),
    path('apply/<int:service_id>/', views.apply_service, name='apply_service'),
    path('status/', views.application_status, name='application_status'),

    # Staff Dashboard and Application Status Update
    path('staff/', views.staff_dashboard, name='staff_dashboard'),
    path('update-status/<int:app_id>/', views.update_status, name='update_status'),

    # Officer Dashboard and Service Management
    path('officer/', views.officer_dashboard, name='officer_dashboard'),
    path('services/', views.manage_services, name='manage_services'),
]
