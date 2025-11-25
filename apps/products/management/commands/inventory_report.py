"""
Management command to generate inventory health report and recommendations
Usage: python manage.py inventory_report
"""

from django.core.management.base import BaseCommand
from apps.products.inventory_manager import InventoryManager
from django.utils import timezone


class Command(BaseCommand):
    help = 'Generate inventory health report and optimization recommendations'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--export',
            action='store_true',
            help='Export report to JSON file',
        )
    
    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('=' * 80))
        self.stdout.write(self.style.SUCCESS('FUNCLE 4x4 - INVENTORY HEALTH REPORT'))
        self.stdout.write(self.style.SUCCESS('=' * 80))
        self.stdout.write('')
        
        # Get inventory report
        report = InventoryManager.get_inventory_health_report()
        
        # Display statistics
        self.stdout.write(self.style.WARNING('INVENTORY STATISTICS:'))
        self.stdout.write(f"  Total SKUs: {report['total_skus']}")
        self.stdout.write(f"  Active SKUs: {report['active_skus']}")
        self.stdout.write(f"  Inactive SKUs: {report['inactive_skus']}")
        self.stdout.write(f"  Featured Products: {report['featured_enabled']}")
        self.stdout.write(f"  Categories: {report['categories']}")
        self.stdout.write(f"  Adventure Packages: {report['packages']}")
        self.stdout.write('')
        
        # Display detailed stats
        stats = InventoryManager.get_inventory_stats()
        self.stdout.write(self.style.WARNING('STOCK LEVEL BREAKDOWN:'))
        self.stdout.write(f"  In Stock: {stats['in_stock']}")
        self.stdout.write(f"  Limited Stock: {stats['limited_stock']}")
        self.stdout.write(f"  Pre-Order: {stats['pre_order']}")
        self.stdout.write(f"  Out of Stock: {stats['out_of_stock']}")
        self.stdout.write('')
        
        self.stdout.write(self.style.WARNING('CATEGORY BREAKDOWN:'))
        self.stdout.write(f"  Vehicle Parts: {stats['parts_count']}")
        self.stdout.write(f"  Camping Gear: {stats['camping_count']}")
        self.stdout.write(f"  Expeditions: {stats['expeditions_count']}")
        self.stdout.write('')
        
        # Display recommendations
        self.stdout.write(self.style.WARNING('OPTIMIZATION RECOMMENDATIONS:'))
        if report['recommendations']:
            for i, rec in enumerate(report['recommendations'], 1):
                priority_style = {
                    'high': self.style.ERROR,
                    'medium': self.style.WARNING,
                    'low': self.style.SUCCESS
                }.get(rec['priority'], self.style.WARNING)
                
                self.stdout.write(f"\n  {i}. [{rec['priority'].upper()}]")
                self.stdout.write(f"     Issue: {rec['message']}")
                self.stdout.write(f"     Action: {rec['action']}")
        else:
            self.stdout.write(self.style.SUCCESS("  ✓ No critical recommendations. Inventory is healthy!"))
        
        self.stdout.write('')
        self.stdout.write(self.style.SUCCESS('=' * 80))
        self.stdout.write(f"Report generated: {report['timestamp']}")
        self.stdout.write(self.style.SUCCESS('=' * 80))
        
        # Export if requested
        if options['export']:
            import json
            filename = f"inventory_report_{timezone.now().strftime('%Y%m%d_%H%M%S')}.json"
            with open(filename, 'w') as f:
                report['timestamp'] = report['timestamp'].isoformat()
                json.dump(report, f, indent=2)
            self.stdout.write(self.style.SUCCESS(f"✓ Report exported to {filename}"))
