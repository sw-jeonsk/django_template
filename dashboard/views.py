from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from products.models import Product
from foods.models import Food
from coupons.models import Coupon

@login_required
def index(request):
    """
    Dashboard index view
    """
    # Get counts of various models
    product_count = Product.objects.count()
    food_count = Food.objects.count()
    active_coupons = Coupon.objects.filter(active=True).count()
    
    # Get latest products and foods
    latest_products = Product.objects.order_by('-created_at')[:5]
    latest_foods = Food.objects.order_by('-created_at')[:5]
    
    context = {
        'product_count': product_count,
        'food_count': food_count,
        'active_coupons': active_coupons,
        'latest_products': latest_products,
        'latest_foods': latest_foods,
    }
    
    return render(request, 'dashboard/index.html', context)

@login_required
def analytics(request):
    """
    Dashboard analytics view
    """
    # Add analytics data here
    
    context = {
        # Add context data here
    }
    
    return render(request, 'dashboard/analytics.html', context)