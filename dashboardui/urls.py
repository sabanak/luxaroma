from django.urls import path
from . import views
urlpatterns = [
    path('',views.home,name="home"),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart_view, name='cart_view'),
    path('increment_item/<int:product_id>/', views.increment_item, name='increment_item'),
    path('decrement_item/<int:product_id>/', views.decrement_item, name='decrement_item'),
    path('delete_item/<int:product_id>/', views.delete_item, name='delete_item'),
    path('checkout/', views.checkout_view, name='checkout'),

]
