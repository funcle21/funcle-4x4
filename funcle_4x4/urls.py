"""
Main URL Configuration
Funcle 4x4 E-Commerce Application
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView

# Custom error handlers
handler404 = 'apps.core.views.custom_404'
handler500 = 'apps.core.views.custom_500'

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),
    
    # Core pages
    path('', include('apps.core.urls', namespace='core')),
    
    # Products
    path('products/', include('apps.products.urls', namespace='products')),
    
    # Contact & Quotes
    path('', include('apps.contact.urls', namespace='contact')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Customize admin site
admin.site.site_header = "Funcle 4x4 Administration"
admin.site.site_title = "Funcle 4x4 Admin"
admin.site.index_title = "Welcome to Funcle 4x4 Admin Panel"
