"""
Inventory Dashboard Utilities
For monitoring and analyzing inventory performance and positioning
"""

from django.db.models import Count, Q, F, Case, When, IntegerField, Avg
from django.utils import timezone
from datetime import timedelta
from .models import Product, Category, AdventurePackage, ExpeditionTicket


class InventoryDashboard:
    """
    Dashboard utilities for inventory analytics and monitoring
    """
    
    @classmethod
    def get_quick_stats(cls):
        """Get quick statistics for dashboard"""
        stats = {
            'total_products': Product.objects.count(),
            'active_products': Product.objects.filter(
                availability__in=['in_stock', 'on_order']
            ).count(),
            'low_stock_items': Product.objects.filter(
                availability='on_order'
            ).count(),
            'out_of_stock': Product.objects.filter(
                availability='out_of_stock'
            ).count(),
            'featured_count': Product.objects.filter(
                is_featured=True
            ).count(),
            'categories': Category.objects.filter(is_active=True).count(),
            'active_packages': AdventurePackage.objects.filter(is_active=True).count(),
            'active_expeditions': ExpeditionTicket.objects.filter(
                is_active=True,
                start_date__gte=timezone.now()
            ).count(),
        }
        return stats
    
    @classmethod
    def get_featured_product_performance(cls):
        """Get performance metrics for featured products"""
        featured = Product.objects.filter(
            is_featured=True
        ).select_related('category').order_by('-created_at')
        
        performance = []
        for product in featured:
            perf = {
                'id': product.id,
                'name': product.name,
                'category': product.category.name,
                'availability': product.availability,
                'condition': product.get_condition_display(),
                'featured': True,
                'url': product.get_absolute_url(),
            }
            performance.append(perf)
        
        return performance
    
    @classmethod
    def get_category_distribution(cls):
        """Get product distribution by category"""
        categories = Category.objects.filter(
            is_active=True
        ).annotate(
            total_products=Count('products'),
            in_stock=Count('products', filter=Q(products__availability='in_stock')),
            limited_stock=Count('products', filter=Q(products__availability='on_order')),
            pre_order=Count('products', filter=Q(products__availability='quote_only')),
            out_of_stock=Count('products', filter=Q(products__availability='out_of_stock')),
        ).order_by('category_type', '-total_products')
        
        distribution = {
            'by_type': {},
            'by_category': []
        }
        
        for category in categories:
            # Add to by_category list
            distribution['by_category'].append({
                'name': category.name,
                'type': category.type,
                'total': category.total_products,
                'in_stock': category.in_stock,
                'limited_stock': category.limited_stock,
                'pre_order': category.pre_order,
                'out_of_stock': category.out_of_stock,
            })
            
            # Organize by type
            if category.type not in distribution['by_type']:
                distribution['by_type'][category.type] = {
                    'total': 0,
                    'categories': []
                }
            
            distribution['by_type'][category.type]['total'] += category.total_products
            distribution['by_type'][category.type]['categories'].append(
                category.name
            )
        
        return distribution
    
    @classmethod
    def get_stock_health_report(cls):
        """Get detailed stock health report"""
        total_products = Product.objects.count()
        
        report = {
            'timestamp': timezone.now(),
            'total_skus': total_products,
            'healthy': {
                'count': Product.objects.filter(availability='in_stock').count(),
                'percentage': 0
            },
            'at_risk': {
                'count': Product.objects.filter(availability='on_order').count(),
                'percentage': 0
            },
            'coming_soon': {
                'count': Product.objects.filter(availability='quote_only').count(),
                'percentage': 0
            },
            'critical': {
                'count': Product.objects.filter(availability='out_of_stock').count(),
                'percentage': 0
            }
        }
        
        # Calculate percentages
        if total_products > 0:
            report['healthy']['percentage'] = round(
                (report['healthy']['count'] / total_products) * 100, 1
            )
            report['at_risk']['percentage'] = round(
                (report['at_risk']['count'] / total_products) * 100, 1
            )
            report['coming_soon']['percentage'] = round(
                (report['coming_soon']['count'] / total_products) * 100, 1
            )
            report['critical']['percentage'] = round(
                (report['critical']['count'] / total_products) * 100, 1
            )
        
        # Add health status
        if report['critical']['percentage'] > 20:
            report['status'] = 'critical'
        elif report['at_risk']['percentage'] > 30:
            report['status'] = 'warning'
        else:
            report['status'] = 'healthy'
        
        return report
    
    @classmethod
    def get_low_stock_products(cls, threshold=5):
        """Get products with low stock for urgent restocking"""
        low_stock = Product.objects.filter(
            availability='on_order'
        ).select_related('category').order_by('created_at')[:threshold]
        
        return list(low_stock)
    
    @classmethod
    def get_adventure_package_status(cls):
        """Get status of adventure packages"""
        packages = AdventurePackage.objects.all().annotate(
            product_count=Count('products'),
            savings=F('regular_price') - F('package_price'),
            savings_percentage=Case(
                When(regular_price__gt=0, 
                     then=(F('savings') / F('regular_price') * 100)),
                default=0,
                output_field=IntegerField()
            )
        ).order_by('-savings_percentage')
        
        status = {
            'total': packages.count(),
            'active': packages.filter(is_active=True).count(),
            'top_savings': [],
            'packages': []
        }
        
        # Get top savings packages
        for package in packages[:3]:
            status['top_savings'].append({
                'name': package.name,
                'savings_percentage': package.savings_percentage,
                'savings_amount': package.savings,
            })
        
        # Get all packages
        for package in packages:
            status['packages'].append({
                'id': package.id,
                'name': package.name,
                'products': package.product_count,
                'is_active': package.is_active,
                'savings_percentage': package.savings_percentage,
                'regular_price': float(package.regular_price),
                'package_price': float(package.package_price),
            })
        
        return status
    
    @classmethod
    def get_expedition_status(cls):
        """Get status of expedition tickets"""
        now = timezone.now()
        expeditions = ExpeditionTicket.objects.filter(
            is_active=True,
            start_date__gte=now
        ).select_related('provider').annotate(
            days_until=Case(
                When(start_date__gte=now, 
                     then=F('start_date__date') - now.date()),
                default=0,
                output_field=IntegerField()
            )
        ).order_by('start_date')
        
        status = {
            'total_active': expeditions.count(),
            'starting_soon': expeditions.filter(
                start_date__lte=now + timedelta(days=7)
            ).count(),
            'full': expeditions.filter(
                current_participants__gte=F('max_group_size')
            ).count(),
            'expeditions': []
        }
        
        # Get expedition details
        for expedition in expeditions[:10]:
            occupancy = 0
            if expedition.max_group_size > 0:
                occupancy = (expedition.current_participants / 
                           expedition.max_group_size) * 100
            
            status['expeditions'].append({
                'id': expedition.id,
                'title': expedition.title,
                'destination': expedition.destination,
                'start_date': expedition.start_date.strftime('%Y-%m-%d'),
                'participants': f"{expedition.current_participants}/{expedition.max_group_size}",
                'occupancy_percentage': round(occupancy, 0),
                'provider': expedition.provider.name,
                'featured': expedition.is_featured,
            })
        
        return status
    
    @classmethod
    def get_inventory_comparison(cls):
        """Compare inventory across categories and types"""
        comparison = {
            'by_type': {},
            'top_categories': [],
            'bottom_categories': []
        }
        
        # Get by type
        types_data = Product.objects.values('category__category_type').annotate(
            count=Count('id'),
            in_stock=Count('id', filter=Q(availability='in_stock')),
            limited=Count('id', filter=Q(availability='on_order')),
        )
        
        for item in types_data:
            comparison['by_type'][item['category__category_type']] = {
                'total': item['count'],
                'in_stock': item['in_stock'],
                'limited': item['limited']
            }
        
        # Get top categories by product count
        top_cats = Category.objects.annotate(
            product_count=Count('products')
        ).order_by('-product_count')[:5]
        
        for cat in top_cats:
            comparison['top_categories'].append({
                'name': cat.name,
                'products': cat.product_count
            })
        
        # Get bottom categories
        bottom_cats = Category.objects.annotate(
            product_count=Count('products')
        ).order_by('product_count')[:5]
        
        for cat in bottom_cats:
            comparison['bottom_categories'].append({
                'name': cat.name,
                'products': cat.product_count
            })
        
        return comparison
    
    @classmethod
    def get_daily_metrics(cls):
        """Get daily inventory metrics"""
        today = timezone.now().date()
        yesterday = today - timedelta(days=1)
        
        metrics = {
            'date': today.isoformat(),
            'products_added_today': Product.objects.filter(
                created_at__date=today
            ).count(),
            'products_added_yesterday': Product.objects.filter(
                created_at__date=yesterday
            ).count(),
            'current_featured': Product.objects.filter(
                is_featured=True
            ).count(),
            'low_stock_items': Product.objects.filter(
                availability='on_order'
            ).count(),
            'out_of_stock_items': Product.objects.filter(
                availability='out_of_stock'
            ).count(),
            'active_packages': AdventurePackage.objects.filter(
                is_active=True
            ).count(),
            'active_expeditions': ExpeditionTicket.objects.filter(
                is_active=True,
                start_date__gte=timezone.now()
            ).count(),
        }
        
        return metrics


class InventoryAlert:
    """
    Alert system for inventory issues
    """
    
    ALERTS = []
    
    @classmethod
    def check_health(cls):
        """Check inventory health and generate alerts"""
        cls.ALERTS = []
        
        # Check for critical low stock
        critical_low = Product.objects.filter(
            availability='on_order'
        ).count()
        
        if critical_low > 50:
            cls.ALERTS.append({
                'level': 'critical',
                'message': f'{critical_low} products in on_order status',
                'action': 'Review inventory levels and reorder'
            })
        
        # Check for high out of stock
        out_of_stock = Product.objects.filter(
            availability='out_of_stock'
        ).count()
        
        if out_of_stock > 100:
            cls.ALERTS.append({
                'level': 'critical',
                'message': f'{out_of_stock} products out of stock',
                'action': 'Prioritize restocking high-demand items'
            })
        
        # Check featured product count
        featured = Product.objects.filter(is_featured=True).count()
        
        if featured < 6:
            cls.ALERTS.append({
                'level': 'warning',
                'message': f'Only {featured} products marked as featured',
                'action': 'Mark more popular products as featured'
            })
        
        # Check for inactive categories
        inactive_cats = Category.objects.filter(
            is_active=False
        ).count()
        
        if inactive_cats > 5:
            cls.ALERTS.append({
                'level': 'info',
                'message': f'{inactive_cats} categories are inactive',
                'action': 'Review and activate relevant categories'
            })
        
        return cls.ALERTS
    
    @classmethod
    def get_alerts(cls):
        """Get all current alerts"""
        return cls.check_health()
