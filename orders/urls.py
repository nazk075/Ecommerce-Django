from django.urls import path
from .views import checkout, orders_view

urlpatterns = [
    path('', orders_view, name='orders'),
    path('checkout/', checkout, name='checkout'),
]
