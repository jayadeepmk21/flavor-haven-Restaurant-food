import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'restaurant.settings')
django.setup()

from core.models import Menu
from django.contrib.auth.models import User

# Create superuser for admin panel
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin')
    print("Admin superuser created! (Username: admin, Password: admin)")

# Menu Data with Indian context
menu_items = [
    {
        'name': 'Butter Chicken',
        'price': 350,
        'description': 'Tender chicken simmered in a rich, creamy tomato gravy.',
        'category': 'main',
        'image': 'https://images.unsplash.com/photo-1603894584373-5ac82b6ae398?auto=format&fit=crop&q=80&w=800'
    },
    {
        'name': 'Chicken Biryani',
        'price': 280,
        'description': 'Aromatic basmati rice cooked with marinated chicken and fragrant spices.',
        'category': 'main',
        'image': 'https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?auto=format&fit=crop&q=80&w=800'
    },
    {
        'name': 'Paneer Tikka',
        'price': 220,
        'description': 'Cubes of cottage cheese marinated in spices and grilled to perfection.',
        'category': 'starters',
        'image': 'https://images.unsplash.com/photo-1567158784826-b186b51bfbc1?auto=format&fit=crop&q=80&w=800'
    },
    {
        'name': 'Samosa',
        'price': 60,
        'description': 'Crispy pastry filled with spiced potatoes and peas.',
        'category': 'starters',
        'image': 'https://images.unsplash.com/photo-1601050690597-df0568f70950?auto=format&fit=crop&q=80&w=800'
    },
    {
        'name': 'Gulab Jamun',
        'price': 100,
        'description': 'Soft milk dumplings soaked in rose-flavored sugar syrup.',
        'category': 'desserts',
        'image': 'https://images.unsplash.com/photo-1593701460599-2d2ddbbce5d6?auto=format&fit=crop&q=80&w=800'
    },
    {
        'name': 'Mango Lassi',
        'price': 120,
        'description': 'Refreshing yogurt-based drink flavored with sweet mangoes.',
        'category': 'drinks',
        'image': 'https://images.unsplash.com/photo-1546549032-9571cd6b27df?auto=format&fit=crop&q=80&w=800'
    },
    {
        'name': 'Garlic Naan',
        'price': 50,
        'description': 'Soft and fluffy Indian bread topped with minced garlic and butter.',
        'category': 'main',
        'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&q=80&w=800'
    },
    {
        'name': 'Masala Chai',
        'price': 40,
        'description': 'Traditional Indian tea brewed with aromatic spices and milk.',
        'category': 'drinks',
        'image': 'https://images.unsplash.com/photo-1571115177098-24c42d640a92?auto=format&fit=crop&q=80&w=800'
    }
]

# Clear existing menu items and add new ones
Menu.objects.all().delete()
for item_data in menu_items:
    Menu.objects.create(**item_data)
    print(f"Added menu item: {item_data['name']}")

print("Data seeding completed successfully!")
