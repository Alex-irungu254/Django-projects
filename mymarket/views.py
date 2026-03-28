from django.shortcuts import render
from rest_framework.decorators import api_view


def Home(request):
  return render(request, 'login.html')
    
    
