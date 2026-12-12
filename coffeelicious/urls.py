"""coffeelicious URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
"""
from django.contrib import admin
from django.urls import path, include, re_path  # ← added re_path
from django.conf import settings
from django.views.static import serve  # ← replaces "static"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('allauth.urls')), #  This path gives us all the urls I need for login logout password resets and so on.
    path('', include('home.urls')), # To view home directory
    path('products/', include('products.urls')), # to view products 
    path('shopping/', include('shopping.urls')), # to view shopping bag
    path('checkout/', include('checkout.urls')), # to view checkout site
    path('profile/', include('profiles.urls')), # to view user profile
    # serve product images (media) also when DEBUG is False, e.g. on Render  ← new
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
]