from django.urls import path
from . import views

app_name = 'coupons'

urlpatterns = [
    path('', views.coupon_list, name='coupon_list'),
    path('<int:coupon_id>/', views.coupon_detail, name='coupon_detail'),
    path('apply/', views.apply_coupon, name='apply_coupon'),
    path('remove/', views.remove_coupon, name='remove_coupon'),
]
