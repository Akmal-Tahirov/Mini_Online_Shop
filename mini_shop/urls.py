"""
URL configuration for mini_shop project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from accounts.views import register_view, login_view, logout_view
from products.views import product_list, product_detail
from cart.views import cart_view, add_to_cart, buy_cart
from rest_framework.routers import DefaultRouter
from products.api_views import ProductViewSet, CategoryViewSet
from cart.api_views import cart_detail, add_to_cart, buy_cart
from accounts.api_views import RegisterView, login_view

router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')
router.register(r'categories', CategoryViewSet, basename='category')

urlpatterns = [
    path('register/', register_view),
    path('login/', login_view),
    path('logout/', logout_view),
    path('', product_list),
    path('product/<int:id>/', product_detail),
    path('cart/', cart_view),
    path('cart/add/<int:product_id>/', add_to_cart),
    path('cart/buy/', buy_cart),
    path('api/', include(router.urls)),
    path('api/cart/', cart_detail),
    path('api/cart/add/', add_to_cart),
    path('api/cart/buy/', buy_cart),
    path('api/register/', RegisterView.as_view()),
    path('api/login/', login_view),
]

