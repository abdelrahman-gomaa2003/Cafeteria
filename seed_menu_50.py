import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cafeteria_project.settings')
django.setup()

from cafeteria.models import Category, MenuItem

# ==========================
# 1️⃣ إضافة الفئات
# ==========================
categories = [
    "Drinks",
    "Desserts",
    "Main Course",
    "Snacks",
    "Salads",
    "Breakfast"
]

for cat_name in categories:
    Category.objects.get_or_create(name=cat_name)

# ==========================
# 2️⃣ إضافة 50 صنف
# ==========================
menu_items = [
    # Drinks (10)
    {"name": "Coca Cola", "category": "Drinks", "price": 10, "description": "Cold soft drink"},
    {"name": "Pepsi", "category": "Drinks", "price": 10, "description": "Refreshing beverage"},
    {"name": "Orange Juice", "category": "Drinks", "price": 15, "description": "Freshly squeezed"},
    {"name": "Lemonade", "category": "Drinks", "price": 12, "description": "Sweet and sour"},
    {"name": "Coffee", "category": "Drinks", "price": 8, "description": "Hot beverage"},
    {"name": "Tea", "category": "Drinks", "price": 7, "description": "Refreshing tea"},
    {"name": "Milkshake", "category": "Drinks", "price": 18, "description": "Vanilla or chocolate"},
    {"name": "Iced Coffee", "category": "Drinks", "price": 15, "description": "Cold coffee"},
    {"name": "Green Tea", "category": "Drinks", "price": 9, "description": "Healthy tea"},
    {"name": "Smoothie", "category": "Drinks", "price": 20, "description": "Mixed fruits"},

    # Desserts (10)
    {"name": "Chocolate Cake", "category": "Desserts", "price": 20, "description": "Rich chocolate"},
    {"name": "Ice Cream", "category": "Desserts", "price": 18, "description": "Vanilla flavor"},
    {"name": "Donut", "category": "Desserts", "price": 10, "description": "Glazed donut"},
    {"name": "Cupcake", "category": "Desserts", "price": 12, "description": "Chocolate cupcake"},
    {"name": "Brownie", "category": "Desserts", "price": 15, "description": "Fudgy brownie"},
    {"name": "Cheesecake", "category": "Desserts", "price": 25, "description": "Creamy cheesecake"},
    {"name": "Apple Pie", "category": "Desserts", "price": 20, "description": "Classic dessert"},
    {"name": "Pudding", "category": "Desserts", "price": 12, "description": "Soft vanilla pudding"},
    {"name": "Macarons", "category": "Desserts", "price": 15, "description": "Colorful French treats"},
    {"name": "Tiramisu", "category": "Desserts", "price": 22, "description": "Coffee-flavored dessert"},

    # Main Course (10)
    {"name": "Cheeseburger", "category": "Main Course", "price": 25, "description": "Beef patty with cheese"},
    {"name": "Chicken Sandwich", "category": "Main Course", "price": 22, "description": "Grilled chicken"},
    {"name": "Pizza Margherita", "category": "Main Course", "price": 30, "description": "Tomato & cheese"},
    {"name": "Pasta Carbonara", "category": "Main Course", "price": 28, "description": "Creamy pasta"},
    {"name": "Grilled Fish", "category": "Main Course", "price": 35, "description": "Freshly grilled"},
    {"name": "Steak", "category": "Main Course", "price": 40, "description": "Tender beef steak"},
    {"name": "Chicken Curry", "category": "Main Course", "price": 30, "description": "Spicy curry"},
    {"name": "Vegetable Stir Fry", "category": "Main Course", "price": 25, "description": "Healthy veggies"},
    {"name": "Fish & Chips", "category": "Main Course", "price": 32, "description": "Classic dish"},
    {"name": "Lasagna", "category": "Main Course", "price": 28, "description": "Layered pasta with cheese"},

    # Snacks (5)
    {"name": "French Fries", "category": "Snacks", "price": 12, "description": "Crispy potato"},
    {"name": "Nachos", "category": "Snacks", "price": 15, "description": "Cheesy nachos"},
    {"name": "Onion Rings", "category": "Snacks", "price": 14, "description": "Golden rings"},
    {"name": "Chicken Wings", "category": "Snacks", "price": 20, "description": "Spicy wings"},
    {"name": "Spring Rolls", "category": "Snacks", "price": 18, "description": "Vegetable rolls"},

    # Salads (5)
    {"name": "Caesar Salad", "category": "Salads", "price": 20, "description": "Lettuce & cheese"},
    {"name": "Greek Salad", "category": "Salads", "price": 22, "description": "Feta & olives"},
    {"name": "Garden Salad", "category": "Salads", "price": 18, "description": "Fresh vegetables"},
    {"name": "Fruit Salad", "category": "Salads", "price": 15, "description": "Seasonal fruits"},
    {"name": "Pasta Salad", "category": "Salads", "price": 20, "description": "Cold pasta mix"},

    # Breakfast (10)
    {"name": "Pancakes", "category": "Breakfast", "price": 18, "description": "Served with syrup"},
    {"name": "Omelette", "category": "Breakfast", "price": 15, "description": "Cheese & vegetables"},
    {"name": "Toast with Jam", "category": "Breakfast", "price": 12, "description": "Buttered toast"},
    {"name": "Bagel", "category": "Breakfast", "price": 14, "description": "With cream cheese"},
    {"name": "French Toast", "category": "Breakfast", "price": 16, "description": "Sweet breakfast"},
    {"name": "Scrambled Eggs", "category": "Breakfast", "price": 15, "description": "Fluffy eggs"},
    {"name": "Breakfast Burrito", "category": "Breakfast", "price": 20, "description": "Tortilla with eggs"},
    {"name": "Cereal Bowl", "category": "Breakfast", "price": 10, "description": "With milk"},
    {"name": "Waffles", "category": "Breakfast", "price": 18, "description": "Served with syrup"},
    {"name": "Breakfast Sandwich", "category": "Breakfast", "price": 17, "description": "Egg & cheese"}
]

for item in menu_items:
    category, _ = Category.objects.get_or_create(name=item["category"])
    menu_item, created = MenuItem.objects.get_or_create(
        name=item["name"],
        defaults={
            "category": category,
            "description": item.get("description", ""),
            "price": item.get("price", 0),
            "available": True
        }
    )
    if created:
        print(f"Added: {menu_item.name}")
    else:
        print(f"Already exists: {menu_item.name}")

