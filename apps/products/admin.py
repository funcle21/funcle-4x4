"""
Products Admin Configuration
Configure Django admin interface for product management
"""

from django.contrib import admin
from .models import (
    Category, LandCruiserModel, Product, ProductImage, 
    AdventurePackage, ExpeditionProvider, ExpeditionTicket
)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Admin configuration for Category model"""
    
    list_display = ['name', 'slug', 'category_type', 'order', 'is_active', 'created_at']
    list_filter = ['category_type', 'is_active', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['category_type', 'order', 'name']
    list_editable = ['order', 'is_active']


@admin.register(LandCruiserModel)
class LandCruiserModelAdmin(admin.ModelAdmin):
    """Admin configuration for Land Cruiser Model"""
    
    list_display = ['name', 'full_name', 'generation', 'years', 'is_active']
    list_filter = ['is_active', 'generation']
    search_fields = ['name', 'full_name', 'generation', 'description']
    ordering = ['generation', 'name']
    list_editable = ['is_active']


class ProductImageInline(admin.TabularInline):
    """Inline admin for product images"""
    
    model = ProductImage
    extra = 1
    fields = ['image', 'alt_text', 'order']
    ordering = ['order']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Admin configuration for Product model"""
    
    list_display = [
        'name',
        'sku',
        'product_type',
        'category',
        'condition',
        'price',
        'availability',
        'is_featured',
        'is_active',
        'created_at'
    ]
    list_filter = [
        'product_type',
        'category',
        'condition',
        'availability',
        'is_featured',
        'is_active',
        'created_at'
    ]
    search_fields = ['name', 'sku', 'description', 'brand']
    prepopulated_fields = {'slug': ('name',)}
    filter_horizontal = ['compatible_models']
    readonly_fields = ['created_at', 'updated_at']
    list_editable = ['is_featured', 'is_active']
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'sku', 'product_type', 'category', 'brand')
        }),
        ('Product Details', {
            'fields': ('description', 'specifications', 'condition')
        }),
        ('Compatibility (Vehicle Parts)', {
            'fields': ('compatible_models',),
            'classes': ('collapse',)
        }),
        ('Camping/Adventure Specs', {
            'fields': (
                'weight', 
                'dimensions', 
                'capacity', 
                'material',
                'color_options',
                'size_options'
            ),
            'classes': ('collapse',),
            'description': 'Additional fields for camping and adventure gear'
        }),
        ('Pricing & Availability', {
            'fields': ('price', 'availability')
        }),
        ('Images', {
            'fields': ('main_image',)
        }),
        ('Status', {
            'fields': ('is_featured', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    inlines = [ProductImageInline]
    
    def get_queryset(self, request):
        """Optimize queryset with select_related"""
        queryset = super().get_queryset(request)
        return queryset.select_related('category')


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    """Admin configuration for Product Images"""
    
    list_display = ['product', 'alt_text', 'order', 'created_at']
    list_filter = ['created_at']
    search_fields = ['product__name', 'alt_text']
    ordering = ['product', 'order']


@admin.register(AdventurePackage)
class AdventurePackageAdmin(admin.ModelAdmin):
    """Admin configuration for Adventure Packages"""
    
    list_display = [
        'name',
        'package_price',
        'regular_price',
        'get_savings_display',
        'is_featured',
        'is_active',
        'created_at'
    ]
    list_filter = ['is_featured', 'is_active', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    filter_horizontal = ['products']
    readonly_fields = ['created_at', 'updated_at', 'get_savings_display', 'get_savings_percentage_display']
    list_editable = ['is_featured', 'is_active']
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'short_description', 'description')
        }),
        ('Products', {
            'fields': ('products',)
        }),
        ('Pricing', {
            'fields': (
                'package_price',
                'regular_price',
                'get_savings_display',
                'get_savings_percentage_display'
            ),
            'description': 'Package price should be less than regular price to show savings'
        }),
        ('Features & Images', {
            'fields': ('features', 'main_image')
        }),
        ('Status', {
            'fields': ('is_featured', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_savings_display(self, obj):
        """Display savings amount"""
        return f"KES {obj.get_savings():,.2f}"
    get_savings_display.short_description = 'Savings'
    
    def get_savings_percentage_display(self, obj):
        """Display savings percentage"""
        return f"{obj.get_savings_percentage()}%"
    get_savings_percentage_display.short_description = 'Savings %'


@admin.register(ExpeditionProvider)
class ExpeditionProviderAdmin(admin.ModelAdmin):
    """Admin configuration for Expedition Provider model"""
    
    list_display = ['name', 'country', 'is_verified', 'rating', 'reviews_count', 'is_active']
    list_filter = ['is_verified', 'is_active', 'country']
    search_fields = ['name', 'description', 'country']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['created_at', 'updated_at']
    list_editable = ['is_verified', 'is_active']
    
    fieldsets = (
        ('Provider Information', {
            'fields': ('name', 'slug', 'country', 'description', 'logo')
        }),
        ('Contact Details', {
            'fields': ('email', 'phone', 'website')
        }),
        ('Rating & Reviews', {
            'fields': ('rating', 'reviews_count')
        }),
        ('Status', {
            'fields': ('is_verified', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(ExpeditionTicket)
class ExpeditionTicketAdmin(admin.ModelAdmin):
    """Admin configuration for Expedition Ticket model"""
    
    list_display = [
        'title',
        'provider',
        'destination_country',
        'start_date',
        'duration_days',
        'difficulty_level',
        'current_participants',
        'max_group_size',
        'price_per_person',
        'is_sold_out',
        'is_featured',
        'is_active'
    ]
    list_filter = [
        'provider',
        'destination_country',
        'difficulty_level',
        'ticket_type',
        'is_featured',
        'is_active',
        'is_sold_out',
        'start_date'
    ]
    search_fields = ['title', 'destination', 'description', 'provider__name']
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ['created_at', 'updated_at', 'get_available_spots']
    list_editable = ['is_featured', 'is_active']
    date_hierarchy = 'start_date'
    
    fieldsets = (
        ('Basic Information', {
            'fields': (
                'provider',
                'title',
                'slug',
                'ticket_type',
                'description',
                'short_description'
            )
        }),
        ('Destination & Details', {
            'fields': (
                'destination',
                'destination_country',
                'difficulty_level',
                'duration_days'
            )
        }),
        ('Dates & Availability', {
            'fields': (
                'start_date',
                'end_date',
                'min_group_size',
                'max_group_size',
                'current_participants',
                'get_available_spots'
            )
        }),
        ('Content & Itinerary', {
            'fields': (
                'highlights',
                'itinerary',
                'inclusions',
                'exclusions',
                'requirements'
            ),
            'classes': ('collapse',)
        }),
        ('Pricing & Discounts', {
            'fields': (
                'price_per_person',
                'currency',
                'group_discount',
                'early_bird_discount'
            ),
            'description': 'Set discount percentages (0-100)'
        }),
        ('Images & Media', {
            'fields': ('main_image', 'gallery_images'),
            'classes': ('collapse',)
        }),
        ('Booking Contact', {
            'fields': (
                'contact_person',
                'contact_email',
                'contact_phone',
                'booking_url'
            )
        }),
        ('Status', {
            'fields': ('is_active', 'is_featured', 'is_sold_out')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_available_spots(self, obj):
        """Display available spots"""
        return obj.get_available_spots()
    get_available_spots.short_description = 'Available Spots'

