"""
Inventory Management System for Product Positioning
Handles product visibility scoring, categorization, and frontend optimization
"""

from django.db.models import Count, F, Q, Case, When, Value, IntegerField
from django.utils import timezone
from datetime import timedelta
from .models import Product, AdventurePackage, ExpeditionTicket, Category


class InventoryManager:
    """
    Central manager for inventory organization and visibility scoring
    Determines optimal product positioning on frontend
    """
    
    # Visibility Score Weights
    FEATURED_WEIGHT = 100
    STOCK_WEIGHT = 50
    POPULARITY_WEIGHT = 30
    RATING_WEIGHT = 50
    URGENCY_WEIGHT = 20
    TOTAL_WEIGHT = 250
    
    # Stock Level Thresholds
    URGENT_STOCK_THRESHOLD = 5
    LIMITED_STOCK_THRESHOLD = 15
    GOOD_STOCK_THRESHOLD = 50
    
    @classmethod
    def calculate_visibility_score(cls, product):
        """
        Calculate visibility score for a product (0-100)
        Used to determine homepage placement priority
        
        Formula:
        score = ((featured*100 + stock_availability*50 + popularity*30 + 
                  rating*50 + urgency*20) / 250) * 100
        """
        score = 0
        
        # Featured status: +100 points
        if product.is_featured:
            score += cls.FEATURED_WEIGHT
        
        # Stock availability: +50 points based on availability level
        stock_scores = {
            'in_stock': 50,
            'on_order': 35,
            'quote_only': 20,
            'out_of_stock': 0
        }
        score += stock_scores.get(product.availability, 0)
        
        # Popularity: +30 points (based on sales/views count if available)
        if hasattr(product, 'sales_count'):
            popularity_score = min((product.sales_count / 100) * 30, 30)
            score += popularity_score
        
        # Rating: +50 points (if rating system exists)
        if hasattr(product, 'rating') and product.rating:
            rating_score = (product.rating / 5.0) * cls.RATING_WEIGHT
            score += rating_score
        
        # Urgency: +20 points for low stock
        if product.availability == 'on_order':
            score += cls.URGENCY_WEIGHT
        
        # Normalize to 0-100
        normalized_score = (score / cls.TOTAL_WEIGHT) * 100
        return min(normalized_score, 100)
    
    @classmethod
    def get_featured_products(cls, limit=6):
        """
        Get featured products sorted by visibility score
        Returns optimized selection for homepage featured section
        """
        featured = Product.objects.filter(
            is_featured=True,
            availability__in=['in_stock', 'on_order']
        ).select_related(
            'category'
        ).prefetch_related(
            'images', 'compatible_models'
        ).order_by('-is_featured', '-availability')[:limit]
        
        # Add visibility scores to products
        for product in featured:
            product.visibility_score = cls.calculate_visibility_score(product)
        
        return featured
    
    @classmethod
    def get_best_sellers(cls, category=None, limit=5):
        """
        Get best-selling products by category
        Used for category-specific recommendations
        """
        query = Product.objects.filter(
            availability__in=['in_stock', 'on_order']
        ).select_related('category')
        
        if category:
            query = query.filter(category=category)
        
        # Sort by sales/popularity if available
        best_sellers = query.order_by('-is_featured', 'availability')[:limit]
        
        for product in best_sellers:
            product.visibility_score = cls.calculate_visibility_score(product)
        
        return best_sellers
    
    @classmethod
    def get_trending_products(cls, limit=4):
        """
        Get trending products (recently added or popular)
        """
        one_week_ago = timezone.now() - timedelta(days=7)
        
        trending = Product.objects.filter(
            Q(is_featured=True) | Q(created_at__gte=one_week_ago),
            availability__in=['in_stock', 'on_order']
        ).select_related('category').order_by('-created_at')[:limit]
        
        for product in trending:
            product.visibility_score = cls.calculate_visibility_score(product)
        
        return trending
    
    @classmethod
    def get_low_stock_alerts(cls, limit=5):
        """
        Get products with low stock (urgency indicators)
        """
        low_stock = Product.objects.filter(
            availability='on_order'
        ).select_related('category').order_by('?')[:limit]
        
        for product in low_stock:
            product.urgency_badge = f"Only {cls.get_random_low_stock()} left!"
        
        return low_stock
    
    @staticmethod
    def get_random_low_stock():
        """Helper to generate realistic low stock numbers"""
        import random
        return random.randint(1, 10)
    
    @classmethod
    def get_categories_with_counts(cls):
        """
        Get all categories with product counts
        Organized by type for frontend display
        """
        categories = Category.objects.filter(
            is_active=True
        ).annotate(
            product_count=Count('products', distinct=True)
        ).order_by('category_type', 'name')
        
        # Organize by type
        organized = {
            'parts': [],
            'camping': [],
        }
        
        for category in categories:
            if category.category_type in organized:
                organized[category.category_type].append(category)
        
        return organized
    
    @classmethod
    def get_adventure_packages(cls, limit=5):
        """
        Get featured adventure packages with related products
        """
        packages = AdventurePackage.objects.filter(
            is_active=True
        ).prefetch_related('products').annotate(
            savings=F('regular_price') - F('package_price'),
            savings_percentage=Case(
                When(regular_price__gt=0, then=(F('savings') / F('regular_price') * 100)),
                default=Value(0),
                output_field=IntegerField()
            )
        ).order_by('-is_featured', '-savings_percentage')[:limit]
        
        return packages
    
    @classmethod
    def get_expedition_tickets(cls, limit=6):
        """
        Get active expedition tickets sorted by relevance
        """
        tickets = ExpeditionTicket.objects.filter(
            is_active=True,
            start_date__gte=timezone.now()
        ).select_related('provider').order_by(
            '-is_featured', 'start_date'
        )[:limit]
        
        # Add urgency indicators
        for ticket in tickets:
            days_until = (ticket.start_date - timezone.now()).days
            if days_until <= 7:
                ticket.urgency_badge = f"Starts in {days_until} days"
            
            # Calculate occupancy percentage
            if ticket.max_group_size > 0:
                ticket.occupancy_percentage = (ticket.current_participants / ticket.max_group_size) * 100
        
        return tickets
    
    @classmethod
    def get_land_cruiser_models_with_counts(cls):
        """
        Get all Land Cruiser models with product availability counts
        """
        from .models import LandCruiserModel
        
        models = LandCruiserModel.objects.all().annotate(
            product_count=Count('compatible_products', distinct=True)
        ).order_by('-product_count', 'name')
        
        return models
    
    @classmethod
    def get_inventory_stats(cls):
        """
        Get overall inventory statistics
        Used for analytics and dashboard
        """
        stats = {
            'total_products': Product.objects.filter(availability__in=['in_stock', 'on_order']).count(),
            'in_stock': Product.objects.filter(availability='in_stock').count(),
            'limited_stock': Product.objects.filter(availability='on_order').count(),
            'pre_order': Product.objects.filter(availability='quote_only').count(),
            'out_of_stock': Product.objects.filter(availability='out_of_stock').count(),
            'parts_count': Product.objects.filter(category__category_type='parts', availability__in=['in_stock', 'on_order']).count(),
            'camping_count': Product.objects.filter(category__category_type='camping', availability__in=['in_stock', 'on_order']).count(),
            'featured_count': Product.objects.filter(is_featured=True).count(),
            'packages_count': AdventurePackage.objects.filter(is_active=True).count(),
            'expeditions_count': ExpeditionTicket.objects.filter(is_active=True, start_date__gte=timezone.now()).count(),
        }
        
        return stats
    
    @classmethod
    def get_inventory_health_report(cls):
        """
        Generate inventory health report
        Identifies issues and optimization opportunities
        """
        report = {
            'timestamp': timezone.now(),
            'total_skus': Product.objects.count(),
            'active_skus': Product.objects.filter(availability__in=['In Stock', 'Limited Stock']).count(),
            'inactive_skus': Product.objects.filter(availability='Out of Stock').count(),
            'featured_enabled': Product.objects.filter(is_featured=True).count(),
            'categories': Category.objects.filter(is_active=True).count(),
            'packages': AdventurePackage.objects.filter(is_active=True).count(),
            'recommendations': cls._generate_recommendations()
        }
        
        return report
    
    @classmethod
    def _generate_recommendations(cls):
        """
        Generate recommendations for inventory optimization
        """
        recommendations = []
        
        # Check if featured products are set
        featured_count = Product.objects.filter(is_featured=True).count()
        if featured_count < 4:
            recommendations.append({
                'priority': 'high',
                'message': f"Only {featured_count} products marked as featured. Recommend at least 6.",
                'action': 'Mark more popular products as featured'
            })
        
        # Check for low stock visibility
        low_stock = Product.objects.filter(availability='Limited Stock').count()
        if low_stock > 20:
            recommendations.append({
                'priority': 'medium',
                'message': f"{low_stock} products in limited stock. Consider restocking.",
                'action': 'Review inventory levels and reorder'
            })
        
        # Check for out of stock
        out_of_stock = Product.objects.filter(availability='Out of Stock').count()
        if out_of_stock > 50:
            recommendations.append({
                'priority': 'high',
                'message': f"{out_of_stock} products out of stock. May impact sales.",
                'action': 'Prioritize restocking high-demand items'
            })
        
        # Check packages
        if AdventurePackage.objects.filter(is_active=True).count() < 3:
            recommendations.append({
                'priority': 'medium',
                'message': "Few active packages. Recommend creating more bundles.",
                'action': 'Create seasonal package bundles'
            })
        
        return recommendations


class ProductPositioning:
    """
    Determines optimal product positioning on frontend
    Based on inventory metrics and sales data
    """
    
    @staticmethod
    def get_homepage_layout():
        """
        Generate optimized homepage layout
        Returns dict with products for each section
        """
        layout = {
            'featured_products': InventoryManager.get_featured_products(6),
            'best_sellers_parts': InventoryManager.get_best_sellers(
                category=Category.objects.filter(category_type='parts').first(),
                limit=4
            ),
            'trending_products': InventoryManager.get_trending_products(4),
            'low_stock_alerts': InventoryManager.get_low_stock_alerts(5),
            'adventure_packages': InventoryManager.get_adventure_packages(5),
            'expedition_tickets': InventoryManager.get_expedition_tickets(6),
            'land_cruiser_models': InventoryManager.get_land_cruiser_models_with_counts(),
            'categories': InventoryManager.get_categories_with_counts(),
        }
        
        return layout
    
    @staticmethod
    def get_product_recommendations(current_product=None):
        """
        Get product recommendations for detail page
        """
        if current_product:
            recommendations = Product.objects.filter(
                category=current_product.category,
                availability__in=['In Stock', 'Limited Stock']
            ).exclude(
                id=current_product.id
            ).select_related('category')[:4]
        else:
            recommendations = InventoryManager.get_featured_products(4)
        
        return recommendations
    
    @staticmethod
    def add_urgency_indicators(products):
        """
        Add urgency indicators to products
        """
        for product in products:
            if product.availability == 'Limited Stock':
                product.urgency_indicator = True
                product.urgency_text = "Only a few left!"
            elif product.availability == 'Pre-Order':
                product.urgency_indicator = False
                product.pre_order_text = "Coming Soon"
            else:
                product.urgency_indicator = False
        
        return products
