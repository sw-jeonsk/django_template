from django.urls import path
from . import views

app_name = 'foods'

urlpatterns = [
    path('', views.food_list, name='food_list'),
    path('<int:food_id>/', views.food_detail, name='food_detail'),
    path('categories/', views.category_list, name='category_list'),
]