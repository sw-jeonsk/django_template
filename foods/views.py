from django.shortcuts import render, get_object_or_404
from .models import Food, FoodCategory

def food_list(request):
    """
    Display a list of all foods
    """
    foods = Food.objects.all()
    categories = FoodCategory.objects.all()
    
    category_id = request.GET.get('category')
    if category_id:
        foods = foods.filter(category_id=category_id)
    
    # Filter by dietary preferences
    is_vegetarian = request.GET.get('vegetarian')
    is_vegan = request.GET.get('vegan')
    is_gluten_free = request.GET.get('gluten_free')
    
    if is_vegetarian:
        foods = foods.filter(is_vegetarian=True)
    if is_vegan:
        foods = foods.filter(is_vegan=True)
    if is_gluten_free:
        foods = foods.filter(is_gluten_free=True)
    
    context = {
        'foods': foods,
        'categories': categories,
    }
    
    return render(request, 'foods/food_list.html', context)

def food_detail(request, food_id):
    """
    Display details of a specific food
    """
    food = get_object_or_404(Food, id=food_id)
    
    context = {
        'food': food,
    }
    
    return render(request, 'foods/food_detail.html', context)

def category_list(request):
    """
    Display a list of all food categories
    """
    categories = FoodCategory.objects.all()
    
    context = {
        'categories': categories,
    }
    
    return render(request, 'foods/category_list.html', context)