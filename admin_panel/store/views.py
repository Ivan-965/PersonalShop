from django.shortcuts import render
from .models import Products, Categories

def home(request):
    products = Products.objects.all()
    categories = Categories.objects.all()

    context = {'products': products, 'categories': categories}

    return render(request, "store/index.html", context)

