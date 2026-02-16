from django.shortcuts import render
from django.contrib.auth import authenticate,login
# Create your views here.

def home_view(request):
   return render(request,'home.html')

def registration_view(request):
   return render(request,'register.html')

def login_view(request):
    render(request,'login.html')
   

