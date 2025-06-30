from django.contrib import admin
from .models import Food, FoodCategory

@admin.register(FoodCategory)
class FoodCategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(Food)
class FoodAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'calories', 'category', 'is_vegetarian', 'is_vegan', 'is_gluten_free')
    list_filter = ('category', 'is_vegetarian', 'is_vegan', 'is_gluten_free', 'created_at')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at', 'updated_at')