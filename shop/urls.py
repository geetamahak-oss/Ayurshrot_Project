from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('track/', views.track_order, name='track_order'), # Ye line missing thi
    path('checkout/<int:product_id>/', views.checkout, name='checkout'), # Checkout ke liye agla rasta
]