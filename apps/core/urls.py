"""
Core App URLs
Homepage, About, Services, SEO sitemaps, and error pages
"""

from django.urls import path
from . import views
from .seo import SitemapView, SitemapProductsView, SitemapPackagesView

app_name = 'core'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('services/', views.ServicesView.as_view(), name='services'),
    
    # SEO Sitemaps
    path('sitemap.xml', SitemapView.as_view(), name='sitemap'),
    path('sitemap-products.xml', SitemapProductsView.as_view(), name='sitemap_products'),
    path('sitemap-packages.xml', SitemapPackagesView.as_view(), name='sitemap_packages'),
]
