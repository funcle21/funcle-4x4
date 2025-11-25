"""
Products Models
Models for managing product catalog, categories, and Land Cruiser models
"""

from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Category(models.Model):
    """Product categories (e.g., Engine, Suspension, Body Parts, Camping Gear)"""
    
    # Category Type Choices
    CATEGORY_TYPE_CHOICES = [
        ('parts', 'Vehicle Parts'),
        ('camping', 'Camping & Adventure'),
    ]
    
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    description = models.TextField(blank=True)
    category_type = models.CharField(
        max_length=30,
        choices=CATEGORY_TYPE_CHOICES,
        default='parts',
        help_text="Type of category - Parts or Camping/Adventure"
    )
    icon = models.CharField(
        max_length=50, 
        blank=True,
        help_text="FontAwesome icon class (e.g., 'fa-engine', 'fa-cog', 'fa-campground')"
    )
    order = models.IntegerField(default=0, help_text="Display order")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = 'Categories'
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return f"{reverse('products:product_list')}?category={self.slug}"


class LandCruiserModel(models.Model):
    """Toyota Land Cruiser models and generations"""
    
    name = models.CharField(
        max_length=50, 
        help_text="Model name (e.g., 'TX', 'V8', 'TZG')"
    )
    full_name = models.CharField(
        max_length=100,
        help_text="Full model name (e.g., 'Land Cruiser V8')"
    )
    generation = models.CharField(
        max_length=50,
        blank=True,
        help_text="Generation series (e.g., '200 Series', '70 Series')"
    )
    years = models.CharField(
        max_length=50,
        blank=True,
        help_text="Production years (e.g., '2008-2021')"
    )
    description = models.TextField(blank=True)
    image = models.ImageField(
        upload_to='landcruiser_models/',
        blank=True,
        null=True
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['generation', 'name']
        verbose_name = 'Land Cruiser Model'
    
    def __str__(self):
        return f"{self.full_name} ({self.years})" if self.years else self.full_name
    
    def get_absolute_url(self):
        return f"{reverse('products:product_list')}?model={self.id}"


class Product(models.Model):
    """Product catalog items - Vehicle Parts and Camping/Adventure Gear"""
    
    # Product Type Choices
    PRODUCT_TYPE_CHOICES = [
        ('vehicle_part', 'Vehicle Part'),
        ('camping_gear', 'Camping Gear'),
        ('adventure_equipment', 'Adventure Equipment'),
        ('clothing', 'Clothing & Footwear'),
        ('safari_gear', 'Safari & Wildlife Gear'),
    ]
    
    # Product Condition Choices
    CONDITION_CHOICES = [
        ('new_oem', 'New - OEM (Original Equipment Manufacturer)'),
        ('new_aftermarket', 'New - Aftermarket'),
        ('new_generic', 'New - Generic/Unbranded'),
        ('used_genuine', 'Used - Genuine Toyota'),
        ('refurbished', 'Refurbished'),
    ]
    
    # Availability Status Choices
    AVAILABILITY_CHOICES = [
        ('in_stock', 'In Stock'),
        ('on_order', 'Available on Order'),
        ('quote_only', 'Quote Only'),
        ('out_of_stock', 'Out of Stock'),
    ]
    
    # Basic Information
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    sku = models.CharField(
        max_length=50, 
        unique=True,
        help_text="Stock Keeping Unit - unique product identifier"
    )
    
    # Product Type
    product_type = models.CharField(
        max_length=30,
        choices=PRODUCT_TYPE_CHOICES,
        default='vehicle_part',
        help_text="Type of product - Parts or Camping/Adventure"
    )
    
    # Categorization
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='products'
    )
    compatible_models = models.ManyToManyField(
        LandCruiserModel,
        related_name='compatible_products',
        blank=True,
        help_text="Land Cruiser models compatible with this part (for vehicle parts)"
    )
    
    # Product Details
    description = models.TextField(help_text="Detailed product description")
    specifications = models.JSONField(
        default=dict,
        blank=True,
        help_text="Technical specifications as key-value pairs"
    )
    condition = models.CharField(
        max_length=20,
        choices=CONDITION_CHOICES,
        default='new_oem'
    )
    
    # Camping/Adventure Gear Specific Fields
    brand = models.CharField(
        max_length=100,
        blank=True,
        help_text="Product brand/manufacturer"
    )
    weight = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Product weight in kg"
    )
    dimensions = models.CharField(
        max_length=100,
        blank=True,
        help_text="Product dimensions (L x W x H)"
    )
    capacity = models.CharField(
        max_length=100,
        blank=True,
        help_text="Capacity (for tents, coolers, backpacks, etc.)"
    )
    material = models.CharField(
        max_length=100,
        blank=True,
        help_text="Primary material(s)"
    )
    color_options = models.JSONField(
        default=list,
        blank=True,
        help_text="Available color options (list)"
    )
    size_options = models.JSONField(
        default=list,
        blank=True,
        help_text="Available size options (list)"
    )
    
    # Pricing & Availability
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Leave blank for quote-only items"
    )
    availability = models.CharField(
        max_length=20,
        choices=AVAILABILITY_CHOICES,
        default='in_stock'
    )
    
    # Images
    main_image = models.ImageField(
        upload_to='products/',
        blank=True,
        null=True
    )
    
    # Status & Features
    is_featured = models.BooleanField(
        default=False,
        help_text="Display on homepage"
    )
    is_active = models.BooleanField(default=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['slug']),
            models.Index(fields=['sku']),
            models.Index(fields=['is_active', 'is_featured']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.sku})"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('products:product_detail', kwargs={'slug': self.slug})
    
    def get_price_display(self):
        """Return formatted price or 'Request Quote'"""
        if self.price:
            return f"KES {self.price:,.2f}"
        return "Request Quote"
    
    def get_condition_badge_class(self):
        """Return CSS class for condition badge"""
        badge_map = {
            'new_oem': 'badge-oem',
            'new_aftermarket': 'badge-aftermarket',
            'used_genuine': 'badge-used',
            'refurbished': 'badge-refurbished',
        }
        return badge_map.get(self.condition, 'badge-secondary')
    
    def get_availability_badge_class(self):
        """Return CSS class for availability badge"""
        badge_map = {
            'in_stock': 'badge-success',
            'on_order': 'badge-warning',
            'quote_only': 'badge-info',
        }
        return badge_map.get(self.availability, 'badge-secondary')


class ProductImage(models.Model):
    """Additional product images"""
    
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='images'
    )
    image = models.ImageField(upload_to='products/gallery/')
    alt_text = models.CharField(
        max_length=200,
        blank=True,
        help_text="Alternative text for accessibility"
    )
    order = models.IntegerField(default=0, help_text="Display order")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order', 'created_at']
    
    def __str__(self):
        return f"Image for {self.product.name}"
    
    def save(self, *args, **kwargs):
        if not self.alt_text:
            self.alt_text = f"{self.product.name} - Image {self.order + 1}"
        super().save(*args, **kwargs)


class AdventurePackage(models.Model):
    """Curated adventure packages combining multiple products"""
    
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    description = models.TextField(
        help_text="Package description and what's included"
    )
    short_description = models.CharField(
        max_length=300,
        blank=True,
        help_text="Brief description for cards/listings"
    )
    
    # Products in this package
    products = models.ManyToManyField(
        Product,
        related_name='adventure_packages',
        help_text="Products included in this package"
    )
    
    # Pricing
    package_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Special package price"
    )
    regular_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Total if bought individually"
    )
    
    # Images
    main_image = models.ImageField(
        upload_to='packages/',
        blank=True,
        null=True,
        help_text="Main package image"
    )
    
    # Features & Highlights
    features = models.JSONField(
        default=list,
        blank=True,
        help_text="List of package features/highlights"
    )
    
    # Status
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(
        default=False,
        help_text="Display on homepage"
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-is_featured', '-created_at']
        verbose_name = 'Adventure Package'
        verbose_name_plural = 'Adventure Packages'
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('products:package_detail', kwargs={'slug': self.slug})
    
    def get_savings(self):
        """Calculate savings amount"""
        return self.regular_price - self.package_price
    
    def get_savings_percentage(self):
        """Calculate savings percentage"""
        if self.regular_price > 0:
            return round((self.get_savings() / self.regular_price) * 100)
        return 0
    
    def get_price_display(self):
        """Return formatted package price"""
        return f"KES {self.package_price:,.2f}"
    
    def get_regular_price_display(self):
        """Return formatted regular price"""
        return f"KES {self.regular_price:,.2f}"


class ExpeditionProvider(models.Model):
    """External expedition providers from other countries"""
    
    name = models.CharField(max_length=200, help_text="Provider company name")
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    description = models.TextField(blank=True, help_text="About the provider")
    country = models.CharField(max_length=100, help_text="Country where provider operates")
    website = models.URLField(blank=True, null=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    
    # Provider Info
    logo = models.ImageField(upload_to='providers/', blank=True, null=True)
    rating = models.DecimalField(
        max_digits=3,
        decimal_places=1,
        default=5.0,
        help_text="Rating out of 5"
    )
    reviews_count = models.IntegerField(default=0)
    
    # Verification
    is_verified = models.BooleanField(default=False, help_text="Verified expedition provider")
    is_active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-is_verified', '-rating', 'name']
        verbose_name = 'Expedition Provider'
        verbose_name_plural = 'Expedition Providers'
    
    def __str__(self):
        return f"{self.name} ({self.country})"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return f"{reverse('products:product_list')}?provider={self.slug}"


class ExpeditionTicket(models.Model):
    """Tickets for external expeditions offered by other providers/countries"""
    
    # Ticket Type Choices
    TICKET_TYPE_CHOICES = [
        ('group_tour', 'Group Tour'),
        ('private_expedition', 'Private Expedition'),
        ('guided_trek', 'Guided Trek'),
        ('safari_package', 'Safari Package'),
        ('climbing_expedition', 'Climbing Expedition'),
        ('cultural_tour', 'Cultural Tour'),
        ('adventure_camp', 'Adventure Camp'),
        ('special_event', 'Special Event'),
    ]
    
    # Difficulty Level Choices
    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('moderate', 'Moderate'),
        ('challenging', 'Challenging'),
        ('extreme', 'Extreme'),
    ]
    
    # Provider and Basic Info
    provider = models.ForeignKey(
        ExpeditionProvider,
        on_delete=models.CASCADE,
        related_name='expedition_tickets'
    )
    
    title = models.CharField(max_length=300, help_text="Expedition title/name")
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    description = models.TextField(help_text="Full expedition description")
    short_description = models.CharField(
        max_length=300,
        blank=True,
        help_text="Brief description for listings"
    )
    
    # Destination & Details
    destination = models.CharField(max_length=200, help_text="Expedition destination")
    destination_country = models.CharField(max_length=100, help_text="Country of destination")
    difficulty_level = models.CharField(
        max_length=20,
        choices=DIFFICULTY_CHOICES,
        default='moderate'
    )
    ticket_type = models.CharField(
        max_length=50,
        choices=TICKET_TYPE_CHOICES,
        help_text="Type of expedition"
    )
    
    # Duration & Dates
    duration_days = models.IntegerField(help_text="Number of days")
    start_date = models.DateField(help_text="Expedition start date")
    end_date = models.DateField(help_text="Expedition end date")
    
    # Highlights & Itinerary
    highlights = models.JSONField(
        default=list,
        blank=True,
        help_text="Key highlights of the expedition (list)"
    )
    itinerary = models.TextField(
        blank=True,
        help_text="Day-by-day itinerary"
    )
    
    # Group Details
    min_group_size = models.IntegerField(default=1, help_text="Minimum participants")
    max_group_size = models.IntegerField(default=20, help_text="Maximum participants")
    current_participants = models.IntegerField(default=0, help_text="Current bookings")
    
    # Inclusions & Requirements
    inclusions = models.JSONField(
        default=list,
        blank=True,
        help_text="What's included (list)"
    )
    exclusions = models.JSONField(
        default=list,
        blank=True,
        help_text="What's not included (list)"
    )
    requirements = models.JSONField(
        default=list,
        blank=True,
        help_text="Physical/documentation requirements (list)"
    )
    
    # Pricing
    price_per_person = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Price per person"
    )
    currency = models.CharField(
        max_length=3,
        default='KES',
        help_text="Currency code (KES, USD, EUR, etc)"
    )
    group_discount = models.DecimalField(
        max_digits=5,
        decimal_places=1,
        default=0,
        help_text="Group discount percentage (0-100)"
    )
    early_bird_discount = models.DecimalField(
        max_digits=5,
        decimal_places=1,
        default=0,
        help_text="Early booking discount percentage"
    )
    
    # Images & Media
    main_image = models.ImageField(
        upload_to='expeditions/',
        blank=True,
        null=True,
        help_text="Main expedition image"
    )
    gallery_images = models.JSONField(
        default=list,
        blank=True,
        help_text="Additional image URLs"
    )
    
    # Contact & Booking
    contact_person = models.CharField(max_length=200, blank=True)
    contact_email = models.EmailField()
    contact_phone = models.CharField(max_length=20, blank=True)
    booking_url = models.URLField(
        blank=True,
        null=True,
        help_text="External booking URL"
    )
    
    # Status & Visibility
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    is_sold_out = models.BooleanField(default=False)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-is_featured', 'start_date', '-created_at']
        verbose_name = 'Expedition Ticket'
        verbose_name_plural = 'Expedition Tickets'
        indexes = [
            models.Index(fields=['destination_country', 'start_date']),
            models.Index(fields=['difficulty_level', 'is_active']),
        ]
    
    def __str__(self):
        return f"{self.title} - {self.destination} ({self.provider.name})"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        
        # Auto-update sold_out status
        if self.current_participants >= self.max_group_size:
            self.is_sold_out = True
        else:
            self.is_sold_out = False
        
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('products:expedition_detail', kwargs={'slug': self.slug})
    
    def get_available_spots(self):
        """Calculate available spots"""
        return max(0, self.max_group_size - self.current_participants)
    
    def is_available(self):
        """Check if expedition has available spots"""
        return self.get_available_spots() > 0 and self.is_active and not self.is_sold_out
    
    def get_price_display(self):
        """Return formatted price per person"""
        return f"{self.currency} {self.price_per_person:,.2f}"
    
    def get_final_price(self, apply_group=False, apply_early_bird=False):
        """Calculate final price with discounts"""
        price = self.price_per_person
        
        if apply_early_bird and self.early_bird_discount > 0:
            price -= (price * self.early_bird_discount / 100)
        
        if apply_group and self.group_discount > 0:
            price -= (price * self.group_discount / 100)
        
        return price
    
    def get_total_saved(self, apply_group=False, apply_early_bird=False):
        """Calculate total savings from discounts"""
        original = self.price_per_person
        final = self.get_final_price(apply_group, apply_early_bird)
        return original - final
    
    def get_discount_percentage(self, apply_group=False, apply_early_bird=False):
        """Calculate total discount percentage"""
        if self.price_per_person == 0:
            return 0
        saved = self.get_total_saved(apply_group, apply_early_bird)
        return round((saved / self.price_per_person) * 100)
