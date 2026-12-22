from django.urls import path
from . import views

urlpatterns = [
    path('', views.login, name='home'),
    path('login/', views.login, name='login'),
    path('register/', views.register, name='register'),
    path('apps/', views.apps, name='apps'),
    path('apps/create/', views.createApps, name='createApps'),
    path('admin-panel/', views.adminPanel, name='adminPanel'),
    path('logout/', views.logout, name='logout'),
]