from django.contrib import admin
from .models import Category, MenuItem, Order, OrderItem

# Inline لعرض الأصناف داخل كل طلب
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1
    readonly_fields = ('subtotal',)  # subtotal غير قابل للتعديل
    autocomplete_fields = ('menu_item',)

# Admin خاص بالطلبات مع Analytics
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'created_at', 'status', 'total_price_display')
    list_filter = ('status', 'created_at')
    search_fields = ('customer_name',)
    inlines = [OrderItemInline]

    # دالة لحساب وعرض total price في الـ Admin
    def total_price_display(self, obj):
        return obj.total_price()
    total_price_display.short_description = 'Total Price'

    # إضافة Analytics فوق جدول الطلبات
    change_list_template = "admin/orders_change_list.html"

    def changelist_view(self, request, extra_context=None):
        extra_context = extra_context or {}
        total_orders = Order.objects.count()
        total_revenue = sum(order.total_price() for order in Order.objects.all())
        extra_context['total_orders'] = total_orders
        extra_context['total_revenue'] = total_revenue
        return super().changelist_view(request, extra_context=extra_context)

# تسجيل الأصناف والفئات
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'available')
    list_filter = ('category', 'available')
    search_fields = ('name', 'category__name')
    list_editable = ('available',)
