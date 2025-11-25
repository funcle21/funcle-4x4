import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'funcle_4x4.settings.development')
django.setup()

from apps.products.models import Category, Product, AdventurePackage

print('='*60)
print('DATABASE VERIFICATION REPORT')
print('='*60)

# Check Categories
print('\n1. CATEGORIES')
print('-'*60)
total_cats = Category.objects.count()
parts_cats = Category.objects.filter(category_type='parts').count()
camping_cats = Category.objects.filter(category_type='camping').count()

print(f'Total Categories: {total_cats}')
print(f'  - Parts Categories: {parts_cats}')
print(f'  - Camping Categories: {camping_cats}')

if camping_cats > 0:
    print('\nCamping Categories:')
    for cat in Category.objects.filter(category_type='camping').order_by('order'):
        print(f'   {cat.name} ({cat.icon})')

# Check Products
print('\n2. PRODUCTS')
print('-'*60)
total_products = Product.objects.count()
parts_products = Product.objects.filter(product_type='vehicle_part').count()
camping_products = Product.objects.filter(product_type__in=['camping_gear', 'adventure_equipment', 'safari_gear']).count()

print(f'Total Products: {total_products}')
print(f'  - Vehicle Parts: {parts_products}')
print(f'  - Camping/Adventure Products: {camping_products}')

if camping_products > 0:
    print('\nSample Camping Products:')
    for product in Product.objects.filter(product_type__in=['camping_gear', 'adventure_equipment', 'safari_gear'])[:5]:
        print(f'   {product.name} - KES {product.price:,.0f}')

# Check Adventure Packages
print('\n3. ADVENTURE PACKAGES')
print('-'*60)
packages = AdventurePackage.objects.filter(is_active=True)
print(f'Total Active Packages: {packages.count()}')

if packages.exists():
    print('\nPackage Details:')
    for pkg in packages:
        print(f'\n   {pkg.name}')
        print(f'     Package Price: KES {pkg.package_price:,.0f}')
        print(f'     Regular Price: KES {pkg.get_regular_price():,.0f}')
        print(f'     Savings: KES {pkg.get_savings():,.0f} ({pkg.get_savings_percentage()}%)')
        print(f'     Items Included: {pkg.products.count()}')

# Overall Status
print('\n4. IMPLEMENTATION STATUS')
print('-'*60)
status = []
status.append(('' if camping_cats >= 10 else '', f'Camping Categories: {camping_cats}/10'))
status.append(('' if camping_products >= 14 else '', f'Camping Products: {camping_products}/14'))
status.append(('' if packages.count() >= 3 else '', f'Adventure Packages: {packages.count()}/3'))

for icon, text in status:
    print(f'{icon} {text}')

print('\n' + '='*60)
print('VERIFICATION COMPLETE')
print('='*60)
