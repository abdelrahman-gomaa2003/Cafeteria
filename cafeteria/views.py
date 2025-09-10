from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import MenuItem, Order, OrderItem, Category, Review
from .forms import CustomUserCreationForm
from django import forms


from django.contrib.auth import logout as auth_logout
# ------------------ Menu List ------------------
def menu_list(request):
    query = request.GET.get('q')
    category_id = request.GET.get('category')
    items = MenuItem.objects.filter(available=True)

    if query:
        items = items.filter(Q(name__icontains=query) | Q(description__icontains=query))

    if category_id and category_id.isdigit():
        items = items.filter(category_id=category_id)

    categories = Category.objects.all()
    return render(request, 'cafeteria/menu.html', {
        'items': items,
        'categories': categories,
        'selected_category': category_id,
        'query': query,
    })

# ------------------ Menu Item Detail & Reviews ------------------
class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']
        widgets = {
            'rating': forms.Select(attrs={'class': 'form-control'}),
            'comment': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

def menu_item_detail(request, item_id):
    item = get_object_or_404(MenuItem, id=item_id)
    reviews = item.reviews.all()

    if request.method == 'POST':
        if request.user.is_authenticated:
            form = ReviewForm(request.POST)
            if form.is_valid():
                review = form.save(commit=False)
                review.menu_item = item
                review.user = request.user
                review.save()
                messages.success(request, "✅ Your review has been added!")
                return redirect('menu_item_detail', item_id=item.id)
        else:
            messages.error(request, "⚠️ You must login to add a review.")
            return redirect('login')
    else:
        form = ReviewForm()

    return render(request, 'cafeteria/menu_item_detail.html', {
        'item': item,
        'reviews': reviews,
        'form': form
    })

# ------------------ Auth ------------------
def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully!")
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'cafeteria/register.html', {'form': form})

# ------------------ Orders ------------------
def add_to_order(request, item_id):
    item = get_object_or_404(MenuItem, id=item_id)
    if request.method == 'POST':
        customer_name = request.POST.get('customer_name', 'Anonymous')
        quantity = int(request.POST.get('quantity', 1))

        if request.user.is_authenticated:
            order, created = Order.objects.get_or_create(
                user=request.user, status='Pending',
                defaults={'customer_name': customer_name}
            )
        else:
            order = Order.objects.create(customer_name=customer_name)

        order_item, item_created = OrderItem.objects.get_or_create(
            order=order, menu_item=item,
            defaults={'quantity': quantity}
        )
        if not item_created:
            order_item.quantity += quantity
            order_item.save()
        return redirect('cart_view')

    return render(request, 'cafeteria/add_to_order.html', {'item': item})

def cart_view(request):
    if request.user.is_authenticated:
        orders = Order.objects.filter(user=request.user, status='Pending').order_by('-created_at')
    else:
        orders = Order.objects.filter(status='Pending').order_by('-created_at')
    return render(request, 'cafeteria/cart.html', {'orders': orders})

def remove_from_cart(request, item_id):
    order_item = get_object_or_404(OrderItem, id=item_id)
    order_item.delete()
    return redirect('cart_view')

def checkout(request):
    if request.user.is_authenticated:
        orders = Order.objects.filter(user=request.user, status='Pending')
    else:
        orders = Order.objects.filter(status='Pending')
    return render(request, 'cafeteria/checkout.html', {'orders': orders})

# ------------------ Order Tracking ------------------
@login_required
def order_tracking(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    progress_map = {'pending': 25, 'preparing': 50, 'ready': 75, 'delivered': 100}
    progress = progress_map.get(order.status.lower(), 0)
    if progress < 50:
        bar_class = 'bg-danger'
    elif progress < 75:
        bar_class = 'bg-warning'
    elif progress < 100:
        bar_class = 'bg-info'
    else:
        bar_class = 'bg-success'

    return render(request, 'cafeteria/order_tracking.html', {
        'order': order,
        'progress': progress,
        'bar_class': bar_class
    })

# ------------------ Order History ------------------
@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).exclude(status='Pending').order_by('-created_at')
    return render(request, 'cafeteria/order_history.html', {'orders': orders})




def logout_view(request):
    auth_logout(request)  # دي بتعمل logout للمستخدم
    return redirect('menu_list')  # بعد الخروج نروح لصفحة المينيو


@login_required
def all_orders_tracking(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')

    progress_map = {
        'pending': {'value': 25, 'class': 'bg-danger'},
        'preparing': {'value': 50, 'class': 'bg-warning'},
        'ready': {'value': 75, 'class': 'bg-info'},
        'delivered': {'value': 100, 'class': 'bg-success'},
    }

    for order in orders:
        order.progress = progress_map.get(order.status.lower(), {'value': 0, 'class': 'bg-secondary'})

    return render(request, 'cafeteria/all_orders_tracking.html', {'orders': orders})
