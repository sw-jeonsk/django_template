from django.shortcuts import render
from products.models import Product
from foods.models import Food
from coupons.models import Coupon

def main_view(request):
    """
    Main page view with tabs for products, foods, and coupons
    """
    # Get a few items from each model to display on the main page
    products = Product.objects.all()[:6]
    foods = Food.objects.all()[:6]
    coupons = Coupon.objects.filter(active=True)[:6]
    
    context = {
        'products': products,
        'foods': foods,
        'coupons': coupons,
    }
    
    return render(request, 'main.html', context)