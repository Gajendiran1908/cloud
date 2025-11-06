from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('agents/', views.agent_list, name='agent_list'),
    path('products/', views.product_list, name='product_list'),
    path('inventory/', views.inventory_list, name='inventory_list'),
]
