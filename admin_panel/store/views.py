from django.shortcuts import render
from .models import Products, Categories
import os


def home(request):
    products = Products.objects.all()
    categories = Categories.objects.all()

    context = {
        'products': products,
        'categories': categories,
        'bot_username': os.getenv("BOT_USERNAME", '').strip().lstrip('@') or 'P_shop404Bot',}

    return render(request, "store/index.html", context)
