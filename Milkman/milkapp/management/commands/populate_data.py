from django.core.management.base import BaseCommand
from milkapp.models import Category


class Command(BaseCommand):
    help = 'Populate initial categories'

    def handle(self, *args, **options):
        categories_data = [
            {
                'name': 'Milk',
                'description': 'Fresh milk - whole, skimmed, and toned',
                'icon': '🥛'
            },
            {
                'name': 'Curd/Yogurt',
                'description': 'Homemade yogurt and curd',
                'icon': '🍶'
            },
            {
                'name': 'Paneer',
                'description': 'Fresh cottage cheese',
                'icon': '🧀'
            },
            {
                'name': 'Ghee',
                'description': 'Pure clarified butter',
                'icon': '🫔'
            },
            {
                'name': 'Butter',
                'description': 'Fresh butter',
                'icon': '🧈'
            },
            {
                'name': 'Cream',
                'description': 'Whipped and cooking cream',
                'icon': '🥣'
            },
            {
                'name': 'Cheese',
                'description': 'Various types of cheese',
                'icon': '🧀'
            },
            {
                'name': 'Ice Cream',
                'description': 'Flavored ice cream',
                'icon': '🍦'
            },
            {
                'name': 'Lassi',
                'description': 'Traditional yogurt drink',
                'icon': '🥤'
            },
            {
                'name': 'Other',
                'description': 'Other dairy products',
                'icon': '🍶'
            },
        ]

        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={
                    'description': cat_data['description'],
                    'icon': cat_data['icon']
                }
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Created category: {category.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Category already exists: {category.name}')
                )
