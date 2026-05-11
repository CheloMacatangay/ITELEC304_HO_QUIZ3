from django.shortcuts import render
from .models import Product

def product_list(request):
    products = Product.objects.all()
    return render(request, 'Product_Display_System/product_list.html', {'products': products})
