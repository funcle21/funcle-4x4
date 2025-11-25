"""
Products App URLs
Product listing and detail pages
"""

from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    # Main product listing
    path('', views.ProductListView.as_view(), name='product_list'),
    
    # Service-specific product listings
    path('autospares/', views.ProductListView.as_view(), {'service': 'autospares'}, name='product_list_autospares'),
    path('camping-gear/', views.ProductListView.as_view(), {'service': 'camping'}, name='product_list_camping'),
    
    # Adventure packages
    path('adventure-packages/', views.AdventurePackageListView.as_view(), name='package_list'),
    path('adventure-packages/<slug:slug>/', views.AdventurePackageDetailView.as_view(), name='package_detail'),
    
    # Expedition tickets
    path('expeditions/', views.ExpeditionListView.as_view(), name='expedition_list'),
    path('expeditions/<slug:slug>/', views.ExpeditionDetailView.as_view(), name='expedition_detail'),
    
    # Product detail
    path('<slug:slug>/', views.ProductDetailView.as_view(), name='product_detail'),
]
