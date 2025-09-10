from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [

   path('order-tracking/', views.all_orders_tracking, name='all_orders_tracking'),
     path('logout/', views.logout_view, name='logout'),
    # Auth
    path('login/', auth_views.LoginView.as_view(template_name='cafeteria/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

    path('register/', views.register, name='register'),

    # Menu
    path('', views.menu_list, name='menu_list'),
    path('menu/', views.menu_list, name='menu_list'),
    path('item/<int:item_id>/', views.menu_item_detail, name='menu_item_detail'),

    # Orders
    path('add/<int:item_id>/', views.add_to_order, name='add_to_order'),
    path('cart/', views.cart_view, name='cart_view'),
    path('checkout/', views.checkout, name='checkout'),
    path('remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('orders/<int:order_id>/tracking/', views.order_tracking, name='order_tracking'),
    path('orders/', views.order_history, name='order_history'), 
]
