from django.shortcuts import render
from rest_framework.decorators import api_view
from item_k.models import Category, Product
from .forms import SignupForm

def Index(request):
  items = Product.objects.filter(is_sold=False) [0:6]
  categories = Category.objects.all()

  return render(request, 'index.html', {
     'categories':categories,
     'items': items,
  })
    
    
def contact(request):
    return render(request, 'contacts.html')


def about(request):
    return render(request, 'about.html')

def signup(request):
   form = SignupForm()

   return render(request, 'signup.html', {
      'form': form
   })