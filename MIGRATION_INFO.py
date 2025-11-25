# Generated migration for camping & adventure gear expansion
# Run with: python manage.py makemigrations products
# Then: python manage.py migrate products

"""
This migration adds:
1. category_type field to Category model (parts vs camping)
2. product_type field to Product model  
3. Camping-specific fields to Product (weight, dimensions, capacity, etc.)
4. New AdventurePackage model for curated bundles
5. Additional condition and availability choices
"""

# New fields added to Category:
# - category_type: CharField with choices ('parts', 'camping')

# New fields added to Product:
# - product_type: CharField with choices (vehicle_part, camping_gear, etc.)
# - brand: CharField for manufacturer
# - weight: DecimalField for product weight in kg
# - dimensions: CharField for L x W x H
# - capacity: CharField for tents, coolers, backpacks
# - material: CharField for primary materials
# - color_options: JSONField for available colors
# - size_options: JSONField for available sizes

# New model: AdventurePackage
# - name, slug, description, short_description
# - products: ManyToMany relationship with Product
# - package_price, regular_price
# - features: JSONField
# - main_image: ImageField
# - is_active, is_featured
# - created_at, updated_at

print("Migration will be created when you run: python manage.py makemigrations products")
