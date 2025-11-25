"""
Core Views
Views for homepage, about, and services pages
"""

from django.views.generic import TemplateView
from django.shortcuts import render
from apps.products.models import Product, Category, LandCruiserModel, AdventurePackage
from apps.products.inventory_manager import InventoryManager, ProductPositioning


class HomeView(TemplateView):
    """
    Homepage view with optimized inventory positioning
    Uses InventoryManager for smart product placement and visibility scoring
    """
    
    template_name = 'core/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Use InventoryManager for optimized product selection
        
        # Featured products: High visibility score, best sellers
        context['featured_products'] = InventoryManager.get_featured_products(limit=6)
        
        # Add visibility scores for frontend display
        for product in context['featured_products']:
            product.visibility_score = InventoryManager.calculate_visibility_score(product)
        
        # Categories organized by type
        categories_dict = InventoryManager.get_categories_with_counts()
        context['categories'] = Category.objects.filter(
            is_active=True
        ).order_by('category_type', 'name')
        
        # Land Cruiser models with product availability counts
        context['land_cruiser_models'] = InventoryManager.get_land_cruiser_models_with_counts()
        
        # Trending products
        context['trending_products'] = InventoryManager.get_trending_products(limit=4)
        
        # Adventure packages with savings calculations
        context['adventure_packages'] = InventoryManager.get_adventure_packages(limit=5)
        
        # Expedition tickets with occupancy and urgency info
        context['expedition_tickets'] = InventoryManager.get_expedition_tickets(limit=6)
        
        # Low stock alerts for urgency indicators
        context['low_stock_alerts'] = InventoryManager.get_low_stock_alerts(limit=5)
        
        # Inventory statistics for analytics
        context['inventory_stats'] = InventoryManager.get_inventory_stats()
        
        # Best sellers by category
        parts_category = Category.objects.filter(category_type='parts').first()
        camping_category = Category.objects.filter(category_type='camping').first()
        
        context['best_sellers_parts'] = InventoryManager.get_best_sellers(
            category=parts_category,
            limit=4
        ) if parts_category else []
        
        context['best_sellers_camping'] = InventoryManager.get_best_sellers(
            category=camping_category,
            limit=4
        ) if camping_category else []
        
        return context


class AboutView(TemplateView):
    """About page view"""
    
    template_name = 'core/about.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Add any about page specific context
        context['page_title'] = 'About Funcle 4x4'
        context['page_description'] = 'Your trusted partner for genuine Toyota Land Cruiser parts in Nairobi, Kenya'
        
        return context


class ServicesView(TemplateView):
    """Services page view"""
    
    template_name = 'core/services.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Add services page specific context
        context['page_title'] = 'Our Services'
        context['page_description'] = 'Comprehensive parts and support for your Land Cruiser'
        
        # Define services
        context['services'] = [
            {
                'icon': 'fa-cogs',
                'title': 'Genuine Parts Supply',
                'description': 'OEM and aftermarket parts for all Land Cruiser models'
            },
            {
                'icon': 'fa-search',
                'title': 'Parts Sourcing',
                'description': 'Can\'t find what you need? We\'ll source it for you'
            },
            {
                'icon': 'fa-wrench',
                'title': 'Expert Advice',
                'description': 'Professional guidance on part selection and compatibility'
            },
            {
                'icon': 'fa-truck',
                'title': 'Delivery Services',
                'description': 'Fast and reliable delivery across Nairobi'
            },
            {
                'icon': 'fa-shield-alt',
                'title': 'Quality Guarantee',
                'description': 'All parts backed by our quality assurance'
            },
            {
                'icon': 'fa-headset',
                'title': 'Customer Support',
                'description': '24/7 support via phone, email, and WhatsApp'
            },
        ]
        
        return context


# Custom Error Handlers
def custom_404(request, exception):
    """Custom 404 error page"""
    return render(request, 'errors/404.html', status=404)


def custom_500(request):
    """Custom 500 error page"""
    return render(request, 'errors/500.html', status=500)
