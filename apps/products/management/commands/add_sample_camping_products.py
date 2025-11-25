"""
Management command to add sample camping products
Usage: python manage.py add_sample_camping_products
"""

from decimal import Decimal
from django.core.management.base import BaseCommand
from apps.products.models import Category, Product


class Command(BaseCommand):
    help = 'Add sample camping and adventure gear products'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS('Adding sample camping products...'))
        
        # Sample Products
        sample_products = [
            # Tents & Shelters
            {
                'name': 'Overland Pro Rooftop Tent - 2 Person',
                'sku': 'RTT-OP-002',
                'category_name': 'Tents & Shelters',
                'product_type': 'camping_gear',
                'brand': 'Overland Pro',
                'description': '''Premium rooftop tent designed for Land Cruiser and 4x4 vehicles. 
                Quick setup in under 2 minutes. Waterproof 420D canvas construction with reinforced aluminum frame. 
                Perfect for Kenyan safaris and overland adventures. Includes high-density foam mattress, 
                telescopic ladder, and protective cover.''',
                'specifications': {
                    'Setup Time': '2 minutes',
                    'Material': '420D Oxford Canvas',
                    'Frame': 'Reinforced Aluminum',
                    'Mattress': 'High-density foam included',
                    'Ladder': 'Telescopic aluminum',
                    'Waterproof': 'Yes - 3000mm',
                    'Windows': '4 mesh windows with covers',
                    'Ventilation': 'Adjustable air vents'
                },
                'condition': 'new_generic',
                'weight': Decimal('52.00'),
                'dimensions': '210 x 125 x 30cm (closed)',
                'capacity': '2 persons',
                'material': '420D Oxford Canvas',
                'color_options': ['Beige', 'Green', 'Grey'],
                'price': Decimal('85000.00'),
                'availability': 'in_stock',
                'is_featured': True
            },
            {
                'name': 'Family Ground Tent - 4 Person',
                'sku': 'GT-FAM-004',
                'category_name': 'Tents & Shelters',
                'product_type': 'camping_gear',
                'brand': 'Safari Gear',
                'description': '''Spacious 4-person dome tent with dual entrances. Excellent ventilation 
                with mesh panels and rainfly. Easy setup with color-coded poles. Perfect for family camping 
                trips in Kenya's national parks.''',
                'specifications': {
                    'Setup Time': '10 minutes',
                    'Doors': '2 D-shaped doors',
                    'Windows': '2 mesh windows',
                    'Rainfly': 'Full coverage',
                    'Floor': 'Bathtub-style PE',
                    'Poles': 'Fiberglass, color-coded'
                },
                'condition': 'new_generic',
                'weight': Decimal('6.50'),
                'dimensions': '240 x 210 x 130cm',
                'capacity': '4 persons',
                'material': 'Polyester with PE floor',
                'color_options': ['Blue', 'Green'],
                'price': Decimal('18500.00'),
                'availability': 'in_stock',
                'is_featured': True
            },
            
            # Sleeping Gear
            {
                'name': 'Premium Sleeping Bag - 4 Season',
                'sku': 'SB-4S-001',
                'category_name': 'Sleeping Gear',
                'product_type': 'camping_gear',
                'brand': 'Wilderness Pro',
                'description': '''High-quality 4-season sleeping bag rated for temperatures down to -10°C. 
                Perfect for cold highland camping. Mummy-style with hood for maximum warmth retention. 
                Soft polyester lining, water-resistant outer shell.''',
                'specifications': {
                    'Temperature Rating': '-10°C to +15°C',
                    'Style': 'Mummy with hood',
                    'Insulation': 'Hollow fiber 400g/m²',
                    'Shell': 'Water-resistant polyester',
                    'Lining': 'Soft polyester',
                    'Length': 'Fits up to 190cm height'
                },
                'condition': 'new_generic',
                'weight': Decimal('2.20'),
                'dimensions': '220 x 80 x 50cm (packed: 40 x 25cm)',
                'material': 'Polyester with hollow fiber insulation',
                'color_options': ['Blue', 'Red', 'Green'],
                'size_options': ['Regular (190cm)', 'Long (210cm)'],
                'price': Decimal('8500.00'),
                'availability': 'in_stock',
                'is_featured': False
            },
            {
                'name': 'Self-Inflating Sleeping Pad',
                'sku': 'SP-SI-001',
                'category_name': 'Sleeping Gear',
                'product_type': 'camping_gear',
                'brand': 'Comfort Camp',
                'description': '''Self-inflating foam sleeping pad for comfortable camping. 
                Provides insulation from cold ground. Compact when rolled. Includes repair kit and stuff sack.''',
                'specifications': {
                    'Thickness': '5cm inflated',
                    'R-Value': '3.5 (3-season)',
                    'Valve': 'Quick inflate/deflate',
                    'Surface': 'Diamond-embossed non-slip'
                },
                'condition': 'new_generic',
                'weight': Decimal('1.80'),
                'dimensions': '185 x 60 x 5cm (rolled: 60 x 18cm)',
                'material': 'Polyester with open-cell foam',
                'color_options': ['Blue', 'Grey'],
                'price': Decimal('6200.00'),
                'availability': 'in_stock'
            },
            
            # Cooking Equipment
            {
                'name': 'Portable Gas Camp Stove - Dual Burner',
                'sku': 'CS-GAS-002',
                'category_name': 'Cooking Equipment',
                'product_type': 'camping_gear',
                'brand': 'Camp Chef',
                'description': '''Reliable dual-burner gas stove for camp cooking. Wind-resistant design. 
                Uses standard butane canisters. Built-in piezo ignition. Folds flat for easy transport.''',
                'specifications': {
                    'Burners': '2 independent burners',
                    'Heat Output': '3000W per burner',
                    'Ignition': 'Piezo auto-ignition',
                    'Fuel': 'Butane canisters (not included)',
                    'Burn Time': '2-3 hours per canister',
                    'Safety': 'Auto shut-off valve'
                },
                'condition': 'new_generic',
                'weight': Decimal('3.50'),
                'dimensions': '68 x 35 x 11cm (folded)',
                'material': 'Stainless steel burners, steel body',
                'price': Decimal('9800.00'),
                'availability': 'in_stock',
                'is_featured': True
            },
            {
                'name': 'Portable Cooler Box - 40L',
                'sku': 'CB-40L-001',
                'category_name': 'Cooking Equipment',
                'product_type': 'camping_gear',
                'brand': 'IceMaster',
                'description': '''Heavy-duty 40L cooler box. Keeps ice for up to 3 days. 
                Thick insulation walls. Ideal for weekend camping trips and safaris.''',
                'specifications': {
                    'Ice Retention': 'Up to 72 hours',
                    'Insulation': 'High-density PU foam',
                    'Drain': 'Leak-proof drain plug',
                    'Handle': 'Reinforced side handles',
                    'Lid': 'Interlocking lid system'
                },
                'condition': 'new_generic',
                'weight': Decimal('5.50'),
                'dimensions': '60 x 40 x 42cm',
                'capacity': '40 liters',
                'material': 'Rotomolded plastic',
                'color_options': ['Blue', 'White'],
                'price': Decimal('12500.00'),
                'availability': 'in_stock'
            },
            {
                'name': '12V Portable Fridge - 35L',
                'sku': 'PF-12V-035',
                'category_name': 'Cooking Equipment',
                'product_type': 'camping_gear',
                'brand': 'CoolDrive',
                'description': '''Portable 12V fridge/freezer for Land Cruiser. Runs on vehicle battery or solar. 
                Digital temperature control. Energy efficient compressor. Perfect for extended overland trips.''',
                'specifications': {
                    'Power': '12V DC / 24V DC / 240V AC',
                    'Temperature Range': '-20°C to +20°C',
                    'Compressor': 'Energy efficient (45W)',
                    'Display': 'Digital LED control panel',
                    'Protection': 'Low voltage protection',
                    'Cable': '3m DC cable included'
                },
                'condition': 'new_generic',
                'weight': Decimal('14.00'),
                'dimensions': '57 x 35 x 48cm',
                'capacity': '35 liters',
                'material': 'ABS plastic with steel reinforcement',
                'price': Decimal('45000.00'),
                'availability': 'on_order',
                'is_featured': True
            },
            
            # Camp Furniture
            {
                'name': 'Folding Camp Chair - Heavy Duty',
                'sku': 'CC-HD-001',
                'category_name': 'Camp Furniture',
                'product_type': 'camping_gear',
                'brand': 'Safari Comfort',
                'description': '''Heavy-duty folding camp chair. Steel frame supports up to 120kg. 
                Padded armrests and cup holder. Compact fold with carry bag.''',
                'specifications': {
                    'Weight Capacity': '120kg',
                    'Frame': 'Steel tubing',
                    'Fabric': '600D Oxford polyester',
                    'Features': 'Cup holder, side pocket',
                    'Setup': 'No assembly required'
                },
                'condition': 'new_generic',
                'weight': Decimal('3.80'),
                'dimensions': '85 x 55 x 90cm (folded: 90 x 16cm)',
                'material': 'Steel frame, polyester fabric',
                'color_options': ['Blue', 'Green', 'Khaki'],
                'price': Decimal('4500.00'),
                'availability': 'in_stock'
            },
            
            # Navigation & Safety
            {
                'name': 'Complete First Aid Kit - Vehicle',
                'sku': 'FAK-VEH-001',
                'category_name': 'Navigation & Safety',
                'product_type': 'adventure_equipment',
                'brand': 'SafeTravel',
                'description': '''Comprehensive first aid kit for vehicles and camping. 
                Contains 120+ items for emergencies. Organized in durable waterproof case. 
                Meets international standards. Essential for safari and overland travel.''',
                'specifications': {
                    'Items': '120+ medical supplies',
                    'Case': 'Waterproof hard case',
                    'Includes': 'Bandages, antiseptics, medications, tools',
                    'Guide': 'Emergency first aid guide included',
                    'Expiry': 'Valid for 3 years'
                },
                'condition': 'new_generic',
                'weight': Decimal('2.00'),
                'dimensions': '30 x 20 x 10cm',
                'material': 'Waterproof ABS case',
                'price': Decimal('7500.00'),
                'availability': 'in_stock',
                'is_featured': True
            },
            {
                'name': 'Handheld GPS Navigator',
                'sku': 'GPS-HH-001',
                'category_name': 'Navigation & Safety',
                'product_type': 'adventure_equipment',
                'brand': 'TrailFinder',
                'description': '''Rugged handheld GPS with Kenya maps preloaded. 
                Tracks your route, marks waypoints. Long battery life. Waterproof design.''',
                'specifications': {
                    'Display': '2.6" color display',
                    'Battery': 'Up to 25 hours',
                    'Waterproof': 'IPX7 rated',
                    'Maps': 'Kenya topo maps preloaded',
                    'Waypoints': '10,000 waypoints',
                    'Tracks': '200 saved tracks'
                },
                'condition': 'new_generic',
                'weight': Decimal('0.25'),
                'dimensions': '15 x 6 x 3cm',
                'material': 'Rugged plastic',
                'price': Decimal('18000.00'),
                'availability': 'on_order'
            },
            
            # Lighting
            {
                'name': 'LED Camping Lantern - Rechargeable',
                'sku': 'LT-LED-RCH',
                'category_name': 'Lighting',
                'product_type': 'camping_gear',
                'brand': 'BrightNight',
                'description': '''Bright LED camping lantern with multiple brightness modes. 
                Rechargeable via USB or solar panel. Doubles as power bank. Water-resistant design.''',
                'specifications': {
                    'Brightness': '1000 lumens max',
                    'Modes': '4 brightness levels + SOS',
                    'Battery': '4400mAh lithium',
                    'Runtime': '10-100 hours',
                    'Charging': 'USB-C + solar panel',
                    'Power Bank': 'Charges phones/devices'
                },
                'condition': 'new_generic',
                'weight': Decimal('0.45'),
                'dimensions': '13 x 8cm',
                'material': 'ABS plastic, solar panel',
                'price': Decimal('3800.00'),
                'availability': 'in_stock'
            },
            
            # Vehicle-Mounted Gear
            {
                'name': 'Recovery Strap Kit - 4x4',
                'sku': 'RS-4X4-KIT',
                'category_name': 'Vehicle-Mounted Gear',
                'product_type': 'adventure_equipment',
                'brand': '4x4 Rescue',
                'description': '''Complete recovery strap kit for Land Cruiser. 
                Includes 9m recovery strap (8 ton), D-shackles, tree protector, and storage bag. 
                Essential for off-road adventures.''',
                'specifications': {
                    'Strap Length': '9 meters',
                    'Capacity': '8 ton (16,000 lbs)',
                    'Includes': 'Recovery strap, 2x D-shackles, tree protector, gloves, bag',
                    'Material': 'Heavy-duty nylon webbing',
                    'Safety': 'Tested and certified'
                },
                'condition': 'new_generic',
                'weight': Decimal('5.00'),
                'dimensions': '35 x 25 x 20cm (in bag)',
                'material': 'Nylon webbing, steel shackles',
                'price': Decimal('12000.00'),
                'availability': 'in_stock',
                'is_featured': True
            },
            {
                'name': 'Roof Rack Cross Bars - Land Cruiser',
                'sku': 'RR-LC-CB',
                'category_name': 'Vehicle-Mounted Gear',
                'product_type': 'adventure_equipment',
                'brand': 'OverlandGear',
                'description': '''Heavy-duty aluminum roof rack cross bars for Land Cruiser. 
                Supports rooftop tents, cargo boxes, and equipment. Easy installation with all hardware included.''',
                'specifications': {
                    'Material': 'Aerospace-grade aluminum',
                    'Load Capacity': '100kg dynamic, 200kg static',
                    'Compatibility': 'Land Cruiser 70, 100, 200 Series',
                    'Installation': 'No drilling required',
                    'Finish': 'Black powder coat'
                },
                'condition': 'new_aftermarket',
                'weight': Decimal('18.00'),
                'dimensions': '120cm length',
                'material': 'Aluminum',
                'color_options': ['Black'],
                'price': Decimal('28000.00'),
                'availability': 'in_stock'
            },
            
            # Safari & Wildlife Gear
            {
                'name': 'Professional Binoculars 10x42',
                'sku': 'BIN-10X42',
                'category_name': 'Safari & Wildlife Gear',
                'product_type': 'safari_gear',
                'brand': 'WildView',
                'description': '''Professional-grade binoculars perfect for wildlife viewing. 
                Crystal clear optics with 10x magnification. Waterproof and fog-proof. 
                Includes neck strap, lens covers, and carry case.''',
                'specifications': {
                    'Magnification': '10x',
                    'Objective Lens': '42mm',
                    'Field of View': '114m at 1000m',
                    'Prism': 'BaK-4 roof prism',
                    'Coating': 'Fully multi-coated',
                    'Waterproof': 'Yes - nitrogen purged'
                },
                'condition': 'new_generic',
                'weight': Decimal('0.75'),
                'dimensions': '18 x 13 x 6cm',
                'material': 'Aluminum alloy body',
                'price': Decimal('15500.00'),
                'availability': 'in_stock',
                'is_featured': True
            },
        ]
        
        created_count = 0
        skipped_count = 0
        
        for product_data in sample_products:
            # Get category
            category_name = product_data.pop('category_name')
            try:
                category = Category.objects.get(name=category_name)
                product_data['category'] = category
                
                # Check if product already exists
                if Product.objects.filter(sku=product_data['sku']).exists():
                    skipped_count += 1
                    self.stdout.write(
                        self.style.WARNING(f'- Product already exists: {product_data["name"]} ({product_data["sku"]})')
                    )
                    continue
                
                # Create product
                product = Product.objects.create(**product_data)
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Created product: {product.name} - KES {product.price}')
                )
                
            except Category.DoesNotExist:
                self.stdout.write(
                    self.style.ERROR(f'✗ Category not found: {category_name}. Run setup_camping_categories first.')
                )
                continue
        
        self.stdout.write('\n' + '='*60)
        self.stdout.write(
            self.style.SUCCESS(f'✅ Created {created_count} new camping products!')
        )
        self.stdout.write(
            self.style.WARNING(f'⊘ Skipped {skipped_count} existing products')
        )
        self.stdout.write(
            self.style.SUCCESS(f'Total camping/adventure products: {Product.objects.exclude(product_type="vehicle_part").count()}')
        )
        self.stdout.write('='*60)
