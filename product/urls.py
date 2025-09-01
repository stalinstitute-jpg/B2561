from django.urls import path
from . import views

urlpatterns = [
    path('products/', views.get_all_products, name='get_all_products'),
    path('order/', views.create_order, name='create_order'),
]