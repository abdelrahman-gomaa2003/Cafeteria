
from django.core.management.base import BaseCommand
from cafeteria.models import Category, MenuItem

class Command(BaseCommand):
    help = 'Seed initial categories and menu items'

    def handle(self, *args, **kwargs):
        categories = ['Drinks', 'Desserts', 'Main Course']
        items = {
            'Drinks': [('Water', 1.0, 'Fresh water'), ('Soda', 2.0, 'Carbonated drink')],
            'Desserts': [('Cake', 3.0, 'Chocolate cake'), ('Ice Cream', 2.5, 'Vanilla ice cream')],
            'Main Course': [('Burger', 5.0, 'Beef burger'), ('Pizza', 6.0, 'Cheese pizza')],
        }

        for cat_name in categories:
            cat, created = Category.objects.get_or_create(name=cat_name)
            for item_name, price, desc in items[cat_name]:
                MenuItem.objects.get_or_create(name=item_name, category=cat, price=price, description=desc)

        self.stdout.write(self.style.SUCCESS('Seed data added successfully!'))
