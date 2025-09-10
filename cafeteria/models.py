from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

# ------------------ Category ------------------
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Category Name")

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"
        ordering = ['name']

    def __str__(self):
        return self.name

# ------------------ Menu Item ------------------
class MenuItem(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='menu_items', verbose_name="Category")
    name = models.CharField(max_length=100, unique=True, verbose_name="Food Name")
    description = models.TextField(verbose_name="Description", blank=True)
    price = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Price")
    available = models.BooleanField(default=True, verbose_name="Available?")
    image = models.ImageField(upload_to='menu_images/', blank=True, null=True)

    class Meta:
        verbose_name = "Menu Item"
        verbose_name_plural = "Menu Items"
        ordering = ['name']

    def __str__(self):
        return f"{self.name} - {self.category.name}"

# ------------------ Order ------------------
class Order(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Preparing', 'Preparing'),
        ('Ready', 'Ready'),
        ('Delivered', 'Delivered'),
    ]
    customer_name = models.CharField(max_length=100, verbose_name="Customer Name")
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="User")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Order Created")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending', verbose_name="Order Status")

    class Meta:
        verbose_name = "Order"
        verbose_name_plural = "Orders"
        ordering = ['-created_at']

    @property
    def total_price(self):
        """Return total price of all items in the order"""
        return sum(item.subtotal for item in self.items.all())

    def __str__(self):
        return f"Order #{self.id} by {self.customer_name}"

# ------------------ Order Item ------------------
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items', verbose_name="Order")
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE, verbose_name="Menu Item")
    quantity = models.PositiveIntegerField(default=1, verbose_name="Quantity")

    class Meta:
        verbose_name = "Order Item"
        verbose_name_plural = "Order Items"

    @property
    def subtotal(self):
        """Return subtotal for this item"""
        return self.menu_item.price * self.quantity

    def __str__(self):
        return f"{self.quantity} x {self.menu_item.name}"

# ------------------ Review ------------------
class Review(models.Model):
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE, related_name='reviews', verbose_name="Menu Item")
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="User")
    rating = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 6)], verbose_name="Rating (1-5)")
    comment = models.TextField(blank=True, verbose_name="Comment")
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name = "Review"
        verbose_name_plural = "Reviews"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.menu_item.name} - {self.rating}⭐ by {self.user.username}"

# ------------------ User Profile ------------------
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    profile_image = models.ImageField(upload_to='profile_images/', default='default.png')

    def __str__(self):
        return self.user.username

# Signal لإنشاء UserProfile تلقائياً عند تسجيل المستخدم
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)
