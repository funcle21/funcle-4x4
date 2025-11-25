"""
Contact Models
Models for handling contact messages and quote requests
"""

from django.db import models
from apps.products.models import Product, LandCruiserModel


class ContactMessage(models.Model):
    """General contact form submissions"""
    
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Contact Message'
        verbose_name_plural = 'Contact Messages'
    
    def __str__(self):
        return f"{self.subject} - {self.full_name} ({self.created_at.strftime('%Y-%m-%d')})"


class QuoteRequest(models.Model):
    """Customer quote requests for parts"""
    
    STATUS_CHOICES = [
        ('new', 'New Request'),
        ('in_progress', 'In Progress'),
        ('quoted', 'Quote Sent'),
        ('closed', 'Closed'),
    ]
    
    # Customer Information
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    
    # Vehicle Information
    land_cruiser_model = models.ForeignKey(
        LandCruiserModel,
        on_delete=models.PROTECT,
        related_name='quote_requests',
        help_text="Customer's Land Cruiser model"
    )
    
    # Request Details
    products = models.ManyToManyField(
        Product,
        through='QuoteItem',
        related_name='quote_requests'
    )
    additional_notes = models.TextField(
        blank=True,
        help_text="Any additional information or special requests"
    )
    
    # Status & Tracking
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Quote Request'
        verbose_name_plural = 'Quote Requests'
    
    def __str__(self):
        return f"Quote #{self.id} - {self.full_name} - {self.get_status_display()}"
    
    def get_total_items(self):
        """Return total number of items in quote request"""
        return self.quote_items.count()
    
    def get_status_badge_class(self):
        """Return CSS class for status badge"""
        badge_map = {
            'new': 'badge-primary',
            'in_progress': 'badge-warning',
            'quoted': 'badge-success',
            'closed': 'badge-secondary',
        }
        return badge_map.get(self.status, 'badge-secondary')


class QuoteItem(models.Model):
    """Individual items in a quote request (through model)"""
    
    quote_request = models.ForeignKey(
        QuoteRequest,
        on_delete=models.CASCADE,
        related_name='quote_items'
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name='quote_items'
    )
    quantity = models.PositiveIntegerField(default=1)
    notes = models.TextField(
        blank=True,
        help_text="Specific notes for this item (e.g., color preference, condition)"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Quote Item'
        verbose_name_plural = 'Quote Items'
    
    def __str__(self):
        return f"{self.quantity}x {self.product.name} (Quote #{self.quote_request.id})"
