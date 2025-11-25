"""
Products Views
Views for product listing and detail pages
"""

from django.views.generic import ListView, DetailView
from django.db.models import Q, Count
from .models import Product, Category, LandCruiserModel, ExpeditionTicket, ExpeditionProvider


class ProductListView(ListView):
    """Product listing with filtering and search"""
    
    model = Product
    template_name = 'products/product_list.html'
    context_object_name = 'products'
    paginate_by = 20
    
    def get_queryset(self):
        """Filter products based on search and filters"""
        queryset = Product.objects.filter(is_active=True).select_related('category')
        
        # Search query
        search_query = self.request.GET.get('q', '')
        if search_query:
            queryset = queryset.filter(
                Q(name__icontains=search_query) |
                Q(description__icontains=search_query) |
                Q(sku__icontains=search_query)
            )
        
        # Category filter
        category_slug = self.request.GET.get('category', '')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        
        # Product type filter (for parts vs camping gear)
        product_type = self.request.GET.get('type', '')
        if product_type == 'parts':
            queryset = queryset.filter(product_type='vehicle_part')
        elif product_type == 'camping':
            queryset = queryset.filter(
                product_type__in=['camping_gear', 'adventure_equipment', 'safari_gear', 'clothing']
            )
        
        # Model filter
        model_id = self.request.GET.get('model', '')
        if model_id:
            queryset = queryset.filter(compatible_models__id=model_id)
        
        # Availability filter
        availability = self.request.GET.get('availability', '')
        if availability:
            queryset = queryset.filter(availability=availability)
        
        # Condition filter
        condition = self.request.GET.get('condition', '')
        if condition:
            queryset = queryset.filter(condition=condition)
        
        # Featured filter
        featured = self.request.GET.get('featured', '')
        if featured:
            queryset = queryset.filter(is_featured=True)
        
        # Sorting
        sort_by = self.request.GET.get('sort', '-created_at')
        allowed_sorts = [
            'name', '-name',
            'price', '-price',
            'created_at', '-created_at'
        ]
        if sort_by in allowed_sorts:
            queryset = queryset.order_by(sort_by)
        
        return queryset.distinct()
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Add filter options to context
        context['categories'] = Category.objects.filter(is_active=True).annotate(
            product_count=Count('products', filter=Q(products__is_active=True))
        )
        context['land_cruiser_models'] = LandCruiserModel.objects.filter(is_active=True)
        context['availability_choices'] = Product.AVAILABILITY_CHOICES
        context['condition_choices'] = Product.CONDITION_CHOICES
        
        # Current filters
        context['current_search'] = self.request.GET.get('q', '')
        context['current_category'] = self.request.GET.get('category', '')
        context['current_model'] = self.request.GET.get('model', '')
        context['current_availability'] = self.request.GET.get('availability', '')
        context['current_condition'] = self.request.GET.get('condition', '')
        context['current_sort'] = self.request.GET.get('sort', '-created_at')
        context['current_type'] = self.request.GET.get('type', '')
        
        # Results count
        context['results_count'] = context['paginator'].count if context.get('paginator') else 0
        
        return context


class AdventurePackageListView(ListView):
    """Adventure packages listing with filtering and search"""
    
    model = 'AdventurePackage'
    template_name = 'packages/adventure_package_list.html'
    context_object_name = 'packages'
    paginate_by = 12
    
    def get_queryset(self):
        """Filter packages based on search and filters"""
        from .models import AdventurePackage
        
        queryset = AdventurePackage.objects.filter(is_active=True).prefetch_related('products')
        
        # Search query
        search_query = self.request.GET.get('q', '')
        if search_query:
            queryset = queryset.filter(
                Q(name__icontains=search_query) |
                Q(description__icontains=search_query) |
                Q(short_description__icontains=search_query)
            )
        
        # Featured filter
        featured = self.request.GET.get('featured', '')
        if featured == 'true':
            queryset = queryset.filter(is_featured=True)
        
        # Price range filter
        min_price = self.request.GET.get('min_price', '')
        max_price = self.request.GET.get('max_price', '')
        
        if min_price:
            try:
                min_price = float(min_price)
                queryset = queryset.filter(package_price__gte=min_price)
            except ValueError:
                pass
        
        if max_price:
            try:
                max_price = float(max_price)
                queryset = queryset.filter(package_price__lte=max_price)
            except ValueError:
                pass
        
        # Sorting
        sort_by = self.request.GET.get('sort', '-is_featured')
        allowed_sorts = [
            'name', '-name',
            'package_price', '-package_price',
            '-is_featured', 'created_at', '-created_at'
        ]
        if sort_by in allowed_sorts:
            queryset = queryset.order_by(sort_by)
        else:
            queryset = queryset.order_by('-is_featured', '-created_at')
        
        return queryset.distinct()
    
    def get_context_data(self, **kwargs):
        from .models import AdventurePackage
        
        context = super().get_context_data(**kwargs)
        
        # Get all packages for price range calculation
        all_packages = AdventurePackage.objects.filter(is_active=True)
        
        if all_packages.exists():
            context['min_price_available'] = all_packages.order_by('package_price').first().package_price
            context['max_price_available'] = all_packages.order_by('-package_price').first().package_price
        else:
            context['min_price_available'] = 0
            context['max_price_available'] = 100000
        
        # Current filters
        context['current_search'] = self.request.GET.get('q', '')
        context['current_min_price'] = self.request.GET.get('min_price', '')
        context['current_max_price'] = self.request.GET.get('max_price', '')
        context['current_featured'] = self.request.GET.get('featured', '')
        context['current_sort'] = self.request.GET.get('sort', '-is_featured')
        
        # Results count
        context['results_count'] = context['paginator'].count if context.get('paginator') else 0
        
        # Featured packages
        context['featured_packages'] = AdventurePackage.objects.filter(
            is_active=True,
            is_featured=True
        ).prefetch_related('products')[:3]
        
        return context


class AdventurePackageDetailView(DetailView):
    """Adventure package detail page"""
    
    model = 'AdventurePackage'
    template_name = 'packages/adventure_package_detail.html'
    context_object_name = 'package'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    
    def get_queryset(self):
        """Only show active packages"""
        from .models import AdventurePackage
        return AdventurePackage.objects.filter(is_active=True).prefetch_related('products')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        package = self.object
        
        # Get related packages (by products or similar features, exclude current)
        from .models import AdventurePackage
        context['related_packages'] = AdventurePackage.objects.filter(
            is_active=True
        ).exclude(id=package.id).prefetch_related('products')[:4]
        
        # Get all products in package
        context['package_products'] = package.products.all()
        
        # Breadcrumb data
        context['breadcrumbs'] = [
            {'name': 'Home', 'url': '/'},
            {'name': 'Adventure Packages', 'url': '/products/adventure-packages/'},
            {'name': package.name, 'url': None}
        ]
        
        return context


class ProductDetailView(DetailView):
    """Product detail page"""
    
    model = Product
    template_name = 'products/product_detail.html'
    context_object_name = 'product'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    
    def get_queryset(self):
        """Only show active products"""
        return Product.objects.filter(is_active=True).select_related('category')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        product = self.object
        
        # Get related products (same category, exclude current)
        context['related_products'] = Product.objects.filter(
            category=product.category,
            is_active=True
        ).exclude(id=product.id).select_related('category')[:4]
        
        # Get all compatible models for this product
        context['compatible_models'] = product.compatible_models.filter(is_active=True)
        
        # Get product images
        context['product_images'] = product.images.all().order_by('order')
        
        # Breadcrumb data
        context['breadcrumbs'] = [
            {'name': 'Home', 'url': '/'},
            {'name': 'Products', 'url': '/products/'},
            {'name': product.category.name, 'url': product.category.get_absolute_url()},
            {'name': product.name, 'url': None}
        ]
        
        return context


class ExpeditionListView(ListView):
    """External expedition listing with filtering and search"""
    
    model = ExpeditionTicket
    template_name = 'expeditions/expedition_list.html'
    context_object_name = 'expeditions'
    paginate_by = 12
    
    def get_queryset(self):
        """Filter expeditions based on search and filters"""
        queryset = ExpeditionTicket.objects.filter(
            is_active=True
        ).select_related('provider').order_by('start_date')
        
        # Search query
        search_query = self.request.GET.get('q', '')
        if search_query:
            queryset = queryset.filter(
                Q(title__icontains=search_query) |
                Q(description__icontains=search_query) |
                Q(destination__icontains=search_query)
            )
        
        # Country filter
        country = self.request.GET.get('country', '')
        if country:
            queryset = queryset.filter(destination_country__iexact=country)
        
        # Provider filter
        provider_slug = self.request.GET.get('provider', '')
        if provider_slug:
            queryset = queryset.filter(provider__slug=provider_slug)
        
        # Difficulty filter
        difficulty = self.request.GET.get('difficulty', '')
        if difficulty:
            queryset = queryset.filter(difficulty_level=difficulty)
        
        # Type filter
        exp_type = self.request.GET.get('type', '')
        if exp_type:
            queryset = queryset.filter(ticket_type=exp_type)
        
        # Duration filter
        min_duration = self.request.GET.get('min_duration', '')
        max_duration = self.request.GET.get('max_duration', '')
        if min_duration:
            queryset = queryset.filter(duration_days__gte=int(min_duration))
        if max_duration:
            queryset = queryset.filter(duration_days__lte=int(max_duration))
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Get all countries for filter
        context['countries'] = ExpeditionTicket.objects.filter(
            is_active=True
        ).values_list('destination_country', flat=True).distinct().order_by('destination_country')
        
        # Get all providers for filter
        context['providers'] = ExpeditionProvider.objects.filter(
            is_active=True
        ).order_by('name')
        
        # Get expedition types for filter
        context['types'] = ExpeditionTicket.TICKET_TYPE_CHOICES
        
        # Get difficulty levels for filter
        context['difficulties'] = ExpeditionTicket.DIFFICULTY_CHOICES
        
        # Featured expeditions
        context['featured_expeditions'] = ExpeditionTicket.objects.filter(
            is_active=True,
            is_featured=True
        ).select_related('provider')[:3]
        
        # Current filters
        context['current_country'] = self.request.GET.get('country', '')
        context['current_provider'] = self.request.GET.get('provider', '')
        context['current_difficulty'] = self.request.GET.get('difficulty', '')
        context['current_type'] = self.request.GET.get('type', '')
        context['search_query'] = self.request.GET.get('q', '')
        
        return context


class ExpeditionDetailView(DetailView):
    """External expedition detail page"""
    
    model = ExpeditionTicket
    template_name = 'expeditions/expedition_detail.html'
    context_object_name = 'expedition'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    
    def get_queryset(self):
        """Only show active expeditions"""
        return ExpeditionTicket.objects.filter(
            is_active=True
        ).select_related('provider')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        expedition = self.object
        
        # Get provider details
        context['provider'] = expedition.provider
        
        # Get similar expeditions (same destination or provider, exclude current)
        context['similar_expeditions'] = ExpeditionTicket.objects.filter(
            is_active=True
        ).filter(
            Q(destination_country=expedition.destination_country) |
            Q(provider=expedition.provider)
        ).exclude(id=expedition.id).select_related('provider')[:4]
        
        # Get provider's other expeditions
        context['provider_expeditions'] = expedition.provider.expedition_tickets.filter(
            is_active=True
        ).exclude(id=expedition.id)[:3]
        
        # Breadcrumb data
        context['breadcrumbs'] = [
            {'name': 'Home', 'url': '/'},
            {'name': 'Expeditions', 'url': '/products/expeditions/'},
            {'name': expedition.destination_country, 'url': f"/products/expeditions/?country={expedition.destination_country}"},
            {'name': expedition.title, 'url': None}
        ]
        
        return context
