from django.shortcuts import render, get_object_or_404
from .models import Product, Category

def product_list(request):
    """
    Display a list of all products
    """
    products = Product.objects.all()
    categories = Category.objects.all()
    
    category_id = request.GET.get('category')
    if category_id:
        products = products.filter(category_id=category_id)
    
    context = {
        'products': products,
        'categories': categories,
    }
    
    return render(request, 'products/product_list.html', context)

def product_detail(request, product_id):
    """
    Display details of a specific product
    """
    product = get_object_or_404(Product, id=product_id)
    
    context = {
        'product': product,
    }
    
    return render(request, 'products/product_detail.html', context)

def category_list(request):
    """
    Display a list of all categories
    """
    categories = Category.objects.all()
    
    context = {
        'categories': categories,
    }
    
    return render(request, 'products/category_list.html', context)