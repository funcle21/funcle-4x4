"""
Management command to populate camping categories and sample products
Usage: python manage.py setup_camping_categories
"""

from django.core.management.base import BaseCommand
from apps.products.models import Category, Product


class Command(BaseCommand):
    help = 'Create camping & adventure gear categories'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS('Creating camping categories...'))
        
        # Camping Categories
        camping_categories = [
            {
                'name': 'Tents & Shelters',
                'category_type': 'camping',
                'description': 'Rooftop tents, ground tents, awnings, and shelter solutions for camping',
                'icon': 'fa-campground',
                'order': 1
            },
            {
                'name': 'Sleeping Gear',
                'category_type': 'camping',
                'description': 'Sleeping bags, pads, mattresses, and camp bedding',
                'icon': 'fa-bed',
                'order': 2
            },
            {
                'name': 'Cooking Equipment',
                'category_type': 'camping',
                'description': 'Camp stoves, cookware, coolers, and portable fridges',
                'icon': 'fa-utensils',
                'order': 3
            },
            {
                'name': 'Camp Furniture',
                'category_type': 'camping',
                'description': 'Chairs, tables, hammocks, and camp comfort items',
                'icon': 'fa-chair',
                'order': 4
            },
            {
                'name': 'Navigation & Safety',
                'category_type': 'camping',
                'description': 'GPS, compasses, first aid, emergency equipment',
                'icon': 'fa-compass',
                'order': 5
            },
            {
                'name': 'Lighting',
                'category_type': 'camping',
                'description': 'Headlamps, lanterns, flashlights, and camp lighting',
                'icon': 'fa-lightbulb',
                'order': 6
            },
            {
                'name': 'Vehicle-Mounted Gear',
                'category_type': 'camping',
                'description': 'Roof racks, cargo carriers, recovery equipment',
                'icon': 'fa-truck-pickup',
                'order': 7
            },
            {
                'name': 'Outdoor Clothing',
                'category_type': 'camping',
                'description': 'Safari jackets, hiking boots, outdoor apparel',
                'icon': 'fa-tshirt',
                'order': 8
            },
            {
                'name': 'Safari & Wildlife Gear',
                'category_type': 'camping',
                'description': 'Binoculars, spotting scopes, wildlife observation equipment',
                'icon': 'fa-binoculars',
                'order': 9
            },
            {
                'name': 'Backpacks & Bags',
                'category_type': 'camping',
                'description': 'Day packs, overnight bags, hydration systems',
                'icon': 'fa-backpack',
                'order': 10
            },
        ]
        
        created_count = 0
        for cat_data in camping_categories:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults=cat_data
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Created category: {category.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'- Category already exists: {category.name}')
                )
        
        self.stdout.write(
            self.style.SUCCESS(f'\n✅ Created {created_count} new camping categories!')
        )
        self.stdout.write(
            self.style.SUCCESS(f'Total camping categories: {Category.objects.filter(category_type="camping").count()}')
        )
