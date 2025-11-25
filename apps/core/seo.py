"""
SEO utilities for Funcle 4x4
Includes sitemap generation and SEO helper functions
"""

from django.views.generic import TemplateView
from django.urls import reverse
from django.utils import timezone
from apps.products.models import Product, Category
from apps.products.models import AdventurePackage  # Assuming this model exists

from datetime import datetime


class SitemapView(TemplateView):
    """
    Serves dynamically generated sitemap.xml
    Includes static pages and all database objects
    """
    template_name = 'sitemap.xml'
    content_type = 'application/xml'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['today'] = timezone.now().strftime('%Y-%m-%d')
        context['categories'] = Category.objects.all()
        return context


class SitemapProductsView(TemplateView):
    """
    Serves product-specific sitemap
    """
    template_name = 'sitemap-products.xml'
    content_type = 'application/xml'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['today'] = timezone.now().strftime('%Y-%m-%d')
        context['products'] = Product.objects.filter(is_active=True)
        return context


class SitemapPackagesView(TemplateView):
    """
    Serves adventure packages sitemap
    """
    template_name = 'sitemap-packages.xml'
    content_type = 'application/xml'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['today'] = timezone.now().strftime('%Y-%m-%d')
        # Adjust this based on your actual AdventurePackage model
        # context['packages'] = AdventurePackage.objects.filter(is_active=True)
        return context


# SEO Helper Functions

def get_page_keywords(page_type, **kwargs):
    """
    Returns optimized keywords for different page types
    """
    keywords_map = {
        'homepage': 'Land Cruiser parts, camping gear, adventure packages, 4x4 equipment, Toyota parts Kenya',
        'products_all': 'Land Cruiser parts, camping gear, 4x4 equipment, autospares, accessories',
        'products_parts': 'Land Cruiser parts, OEM parts, aftermarket parts, autospares, Toyota components',
        'products_camping': 'camping gear, camping equipment, adventure equipment, 4x4 camping, expedition gear',
        'services': 'Land Cruiser autospares, OEM parts, camping equipment, adventure packages, 4x4 services',
        'about': 'about Funcle 4x4, Land Cruiser specialist, 4x4 company, automotive expertise',
        'contact': 'contact Funcle 4x4, customer service, Land Cruiser support, Nairobi contact',
        'packages': 'adventure packages, expedition bundles, 4x4 expeditions, Kenya tours, camping packages',
        'product_detail': f"{kwargs.get('product_name', 'product')}, Land Cruiser parts, camping gear, 4x4 equipment",
    }
    return keywords_map.get(page_type, 'Land Cruiser, camping, 4x4, adventure')


def get_page_description(page_type, **kwargs):
    """
    Returns optimized meta descriptions for different page types
    """
    descriptions_map = {
        'homepage': 'Funcle 4x4 - Your complete 4x4 adventure outfitter. Genuine Land Cruiser parts, premium camping gear, and curated adventure packages in Nairobi, Kenya.',
        'products_all': 'Browse our complete catalog of Land Cruiser parts, camping gear, and adventure equipment. Shop genuine autospares and premium camping gear.',
        'products_parts': 'Genuine OEM and certified aftermarket Land Cruiser parts. Complete range of autospares for all Land Cruiser models at Funcle 4x4.',
        'products_camping': 'Premium camping gear and adventure equipment for your 4x4 expeditions. Shop quality camping equipment at Funcle 4x4 in Nairobi, Kenya.',
        'services': 'Explore Funcle 4x4 services: Genuine autospares, premium camping gear, and curated adventure packages. Your complete 4x4 outfitter.',
        'about': 'Learn about Funcle 4x4 - Nairobi\'s premier destination for Land Cruiser parts, camping gear, and adventure packages since [year].',
        'contact': 'Contact Funcle 4x4 for inquiries about Land Cruiser parts, camping gear, and adventure packages. Phone, email, and contact form available.',
        'packages': 'Discover expertly curated adventure packages for unforgettable 4x4 expeditions in Kenya. Browse guides, prices, and book your next adventure.',
        'product_detail': f"{kwargs.get('product_name', 'Product')} - {kwargs.get('description', 'Genuine Land Cruiser parts and camping equipment')} at Funcle 4x4.",
    }
    return descriptions_map.get(page_type, 'Funcle 4x4 - Your trusted 4x4 adventure outfitter in Nairobi, Kenya.')


def get_canonical_url(page_type, **kwargs):
    """
    Returns canonical URL for different page types
    Prevents duplicate content issues
    """
    base_url = 'https://funcle4x4.com'
    
    url_map = {
        'homepage': '/',
        'products_all': '/products/',
        'products_parts': '/products/?type=parts',
        'products_camping': '/products/?type=camping',
        'services': '/services/',
        'about': '/about/',
        'contact': '/contact/',
        'packages': '/packages/',
        'product_detail': f"/products/{kwargs.get('product_id')}/",
    }
    
    return f"{base_url}{url_map.get(page_type, '/')}"


def generate_structured_data(data_type, **kwargs):
    """
    Generates JSON-LD structured data for different content types
    """
    import json
    
    if data_type == 'organization':
        return {
            "@context": "https://schema.org",
            "@type": "Organization",
            "name": "Funcle 4x4",
            "url": "https://funcle4x4.com",
            "logo": "https://funcle4x4.com/static/images/funcle-logo.png",
            "description": "Genuine Toyota Land Cruiser parts, camping gear, and adventure packages in Nairobi, Kenya",
            "contactPoint": {
                "@type": "ContactPoint",
                "telephone": kwargs.get('phone', '+254-XXX-XXXX'),
                "contactType": "Customer Service"
            },
            "address": {
                "@type": "PostalAddress",
                "streetAddress": kwargs.get('street', 'Your Street Address'),
                "addressLocality": "Nairobi",
                "addressRegion": "Nairobi",
                "postalCode": "00100",
                "addressCountry": "KE"
            },
            "sameAs": [
                "https://www.facebook.com/funcle4x4",
                "https://www.instagram.com/funcle4x4",
                "https://www.twitter.com/funcle4x4",
            ]
        }
    
    elif data_type == 'product':
        return {
            "@context": "https://schema.org/",
            "@type": "Product",
            "name": kwargs.get('name', 'Product'),
            "image": kwargs.get('image', ''),
            "description": kwargs.get('description', ''),
            "brand": {
                "@type": "Brand",
                "name": "Funcle 4x4"
            },
            "offers": {
                "@type": "Offer",
                "url": kwargs.get('url', ''),
                "priceCurrency": "KES",
                "price": kwargs.get('price', '0'),
                "availability": "https://schema.org/InStock"
            }
        }
    
    elif data_type == 'local_business':
        return {
            "@context": "https://schema.org",
            "@type": "LocalBusiness",
            "name": "Funcle 4x4",
            "image": "https://funcle4x4.com/static/images/funcle-logo.png",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": kwargs.get('street', 'Your Street Address'),
                "addressLocality": "Nairobi",
                "addressRegion": "Nairobi",
                "postalCode": "00100",
                "addressCountry": "KE"
            },
            "telephone": kwargs.get('phone', '+254-XXX-XXXX'),
            "url": "https://funcle4x4.com",
            "priceRange": "$$"
        }
    
    elif data_type == 'breadcrumb':
        return {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": kwargs.get('items', [])
        }
    
    return {}
