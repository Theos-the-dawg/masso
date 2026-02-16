from django.contrib import admin
from django.urls import path, include

from .views import (home_view,registration_view,login_view,)
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', home_view, name='home'),
    path('register/', registration_view, name='register'),
    path('login/', login_view, name='login'),
]

