"""
Management command to create sample adventure packages
Usage: python manage.py create_adventure_packages
"""

from decimal import Decimal
from django.core.management.base import BaseCommand
from apps.products.models import Product, AdventurePackage


class Command(BaseCommand):
    help = 'Create sample adventure packages'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS('Creating adventure packages...'))
        
        # Sample Adventure Packages
        packages = [
            {
                'name': 'Weekend Warrior Package',
                'short_description': 'Everything you need for a perfect weekend camping trip',
                'description': '''Complete package for weekend camping adventures. Includes quality tent, 
                sleeping gear, cooking equipment, and camp furniture. Perfect for 2-4 people exploring 
                Kenya's beautiful camping destinations.
                
                Package includes:
                - Family Ground Tent (4-person)
                - 2x Premium Sleeping Bags
                - 2x Self-Inflating Sleeping Pads
                - Portable Gas Camp Stove
                - Portable Cooler Box (40L)
                - 4x Folding Camp Chairs
                - LED Camping Lantern
                - Complete First Aid Kit
                
                Everything you need to start your adventure!''',
                'product_skus': [
                    'GT-FAM-004',  # Ground Tent
                    'SB-4S-001',   # Sleeping Bag (x2)
                    'SP-SI-001',   # Sleeping Pad (x2)
                    'CS-GAS-002',  # Camp Stove
                    'CB-40L-001',  # Cooler Box
                    'CC-HD-001',   # Camp Chair
                    'LT-LED-RCH',  # Lantern
                    'FAK-VEH-001', # First Aid Kit
                ],
                'package_price': Decimal('65000.00'),
                'regular_price': Decimal('75400.00'),
                'features': [
                    'Complete setup for 4 people',
                    'Quality gear tested for African conditions',
                    'Easy setup and pack down',
                    'Includes safety equipment',
                    'Save KES 10,400!',
                    'Free delivery within Nairobi'
                ],
                'is_featured': True
            },
            {
                'name': 'Overland Explorer Package',
                'short_description': 'Premium gear for serious overland adventures',
                'description': '''Premium overland adventure package for Land Cruiser owners. 
                Includes rooftop tent, portable fridge, recovery equipment, and navigation tools. 
                Everything needed for extended off-road expeditions.
                
                Package includes:
                - Overland Pro Rooftop Tent (2-person)
                - 12V Portable Fridge (35L)
                - Recovery Strap Kit
                - Roof Rack Cross Bars
                - Handheld GPS Navigator
                - Complete First Aid Kit
                - Professional Binoculars
                - LED Camping Lantern
                
                Turn your Land Cruiser into the ultimate adventure vehicle!''',
                'product_skus': [
                    'RTT-OP-002',  # Rooftop Tent
                    'PF-12V-035',  # Portable Fridge
                    'RS-4X4-KIT',  # Recovery Kit
                    'RR-LC-CB',    # Roof Rack
                    'GPS-HH-001',  # GPS
                    'FAK-VEH-001', # First Aid
                    'BIN-10X42',   # Binoculars
                    'LT-LED-RCH',  # Lantern
                ],
                'package_price': Decimal('195000.00'),
                'regular_price': Decimal('218800.00'),
                'features': [
                    'Complete Land Cruiser setup',
                    'Premium overland equipment',
                    'Recovery & navigation gear included',
                    'Professional-grade components',
                    'Save KES 23,800!',
                    'Installation support available',
                    'Free delivery within Nairobi'
                ],
                'is_featured': True
            },
            {
                'name': 'Safari Enthusiast Package',
                'short_description': 'Perfect for wildlife viewing and photography',
                'description': '''Curated package for wildlife enthusiasts and photographers. 
                Quality observation equipment and comfortable camping setup for safari adventures.
                
                Package includes:
                - Family Ground Tent (4-person)
                - 2x Premium Sleeping Bags
                - Professional Binoculars 10x42
                - Folding Camp Chairs (4x)
                - Portable Cooler Box
                - LED Camping Lantern
                - Complete First Aid Kit
                
                Ideal for game drives and wildlife photography trips!''',
                'product_skus': [
                    'GT-FAM-004',  # Ground Tent
                    'SB-4S-001',   # Sleeping Bag
                    'BIN-10X42',   # Binoculars
                    'CC-HD-001',   # Camp Chairs
                    'CB-40L-001',  # Cooler
                    'LT-LED-RCH',  # Lantern
                    'FAK-VEH-001', # First Aid
                ],
                'package_price': Decimal('58000.00'),
                'regular_price': Decimal('66000.00'),
                'features': [
                    'Wildlife observation gear',
                    'Comfortable camp setup',
                    'Perfect for families',
                    'Quality optics included',
                    'Save KES 8,000!',
                    'Free delivery within Nairobi'
                ],
                'is_featured': False
            },
        ]
        
        created_count = 0
        skipped_count = 0
        
        for package_data in packages:
            # Get products by SKU
            product_skus = package_data.pop('product_skus')
            
            # Check if package already exists
            if AdventurePackage.objects.filter(name=package_data['name']).exists():
                skipped_count += 1
                self.stdout.write(
                    self.style.WARNING(f'- Package already exists: {package_data["name"]}')
                )
                continue
            
            # Create package
            package = AdventurePackage.objects.create(**package_data)
            
            # Add products to package
            products_added = 0
            for sku in product_skus:
                try:
                    product = Product.objects.get(sku=sku)
                    package.products.add(product)
                    products_added += 1
                except Product.DoesNotExist:
                    self.stdout.write(
                        self.style.WARNING(f'  ! Product not found: {sku}')
                    )
            
            created_count += 1
            savings = package.get_savings()
            savings_pct = package.get_savings_percentage()
            self.stdout.write(
                self.style.SUCCESS(
                    f'✓ Created package: {package.name}\n'
                    f'  Price: KES {package.package_price:,.2f} (Save KES {savings:,.2f} - {savings_pct}%)\n'
                    f'  Products: {products_added} items'
                )
            )
        
        self.stdout.write('\n' + '='*60)
        self.stdout.write(
            self.style.SUCCESS(f'✅ Created {created_count} new adventure packages!')
        )
        self.stdout.write(
            self.style.WARNING(f'⊘ Skipped {skipped_count} existing packages')
        )
        self.stdout.write(
            self.style.SUCCESS(f'Total adventure packages: {AdventurePackage.objects.count()}')
        )
        self.stdout.write('='*60)
