"""
Contact Admin Configuration
Configure Django admin interface for contact messages and quote requests
"""

from django.contrib import admin
from .models import ContactMessage, QuoteRequest, QuoteItem


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    """Admin configuration for Contact Messages"""
    
    list_display = [
        'subject',
        'full_name',
        'email',
        'phone',
        'is_read',
        'created_at'
    ]
    list_filter = ['is_read', 'created_at']
    search_fields = ['full_name', 'email', 'subject', 'message']
    readonly_fields = ['created_at']
    date_hierarchy = 'created_at'
    list_editable = ['is_read']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Contact Information', {
            'fields': ('full_name', 'email', 'phone')
        }),
        ('Message', {
            'fields': ('subject', 'message')
        }),
        ('Status', {
            'fields': ('is_read', 'created_at')
        }),
    )
    
    def has_add_permission(self, request):
        """Disable manual addition of contact messages"""
        return False


class QuoteItemInline(admin.TabularInline):
    """Inline admin for quote items"""
    
    model = QuoteItem
    extra = 0
    fields = ['product', 'quantity', 'notes']
    readonly_fields = ['created_at']
    autocomplete_fields = ['product']


@admin.register(QuoteRequest)
class QuoteRequestAdmin(admin.ModelAdmin):
    """Admin configuration for Quote Requests"""
    
    list_display = [
        'id',
        'full_name',
        'email',
        'phone',
        'land_cruiser_model',
        'status',
        'get_items_count',
        'created_at',
        'updated_at'
    ]
    list_filter = ['status', 'land_cruiser_model', 'created_at']
    search_fields = ['full_name', 'email', 'phone', 'additional_notes']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'created_at'
    list_editable = ['status']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Customer Information', {
            'fields': ('full_name', 'email', 'phone')
        }),
        ('Vehicle Information', {
            'fields': ('land_cruiser_model',)
        }),
        ('Request Details', {
            'fields': ('additional_notes',)
        }),
        ('Status & Tracking', {
            'fields': ('status', 'created_at', 'updated_at')
        }),
    )
    
    inlines = [QuoteItemInline]
    
    def get_items_count(self, obj):
        """Display number of items in quote"""
        return obj.quote_items.count()
    get_items_count.short_description = 'Items'
    
    def get_queryset(self, request):
        """Optimize queryset with select_related and prefetch_related"""
        queryset = super().get_queryset(request)
        return queryset.select_related('land_cruiser_model').prefetch_related('quote_items')
    
    def has_add_permission(self, request):
        """Disable manual addition of quote requests"""
        return False


@admin.register(QuoteItem)
class QuoteItemAdmin(admin.ModelAdmin):
    """Admin configuration for Quote Items"""
    
    list_display = [
        'quote_request',
        'product',
        'quantity',
        'created_at'
    ]
    list_filter = ['created_at']
    search_fields = ['product__name', 'quote_request__full_name', 'notes']
    readonly_fields = ['created_at']
    autocomplete_fields = ['product', 'quote_request']
    ordering = ['-created_at']
    
    def has_add_permission(self, request):
        """Disable manual addition (use inline in QuoteRequest instead)"""
        return False
