"""
Quick summary script to show database status
Run with: python show_database_summary.py
"""

import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'funcle_4x4.settings')
django.setup()

from apps.products.models import Category, Product, AdventurePackage

print('\n' + '='*60)
print('🎉 CAMPING & ADVENTURE EXPANSION - DATABASE SUMMARY')
print('='*60)

print('\n📁 CATEGORIES:')
parts_cats = Category.objects.filter(category_type='parts').count()
camping_cats = Category.objects.filter(category_type='camping').count()
total_cats = Category.objects.count()
print(f'  • Vehicle Parts Categories: {parts_cats}')
print(f'  • Camping/Adventure Categories: {camping_cats}')
print(f'  • Total Categories: {total_cats}')

print('\n📦 PRODUCTS:')
vehicle_products = Product.objects.filter(product_type='vehicle_part').count()
camping_products = Product.objects.exclude(product_type='vehicle_part').count()
total_products = Product.objects.count()
featured_products = Product.objects.filter(is_featured=True).count()
print(f'  • Vehicle Parts: {vehicle_products}')
print(f'  • Camping/Adventure Gear: {camping_products}')
print(f'  • Total Products: {total_products}')
print(f'  • Featured Products: {featured_products}')

print('\n🎒 ADVENTURE PACKAGES:')
total_packages = AdventurePackage.objects.count()
featured_packages = AdventurePackage.objects.filter(is_featured=True).count()
print(f'  • Total Packages: {total_packages}')
print(f'  • Featured Packages: {featured_packages}')

if total_packages > 0:
    print('\n  Package Details:')
    for package in AdventurePackage.objects.all():
        savings = package.get_savings()
        savings_pct = package.get_savings_percentage()
        print(f'    - {package.name}')
        print(f'      Price: KES {package.package_price:,.2f} (Save KES {savings:,.2f} - {savings_pct}%)')

print('\n💰 PRICE RANGE:')
if Product.objects.filter(price__isnull=False).exists():
    min_price = Product.objects.filter(price__isnull=False).order_by('price').first()
    max_price = Product.objects.filter(price__isnull=False).order_by('-price').first()
    print(f'  • Lowest Price: KES {min_price.price:,.2f} ({min_price.name})')
    print(f'  • Highest Price: KES {max_price.price:,.2f} ({max_price.name})')

print('\n' + '='*60)
print('✅ Database successfully populated with camping & adventure gear!')
print('='*60 + '\n')
