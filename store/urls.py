from django.urls import path
from .views import CategoryListView, ProductListView
from .views import CartView, AddToCartView, RemoveFromCartView
from .views import CreateOrderView, OrderListView
from .views import NewArrivalsView, TopSellingView
from .views import ProductDetailView
from .views import create_order
from .views import register_view, login_view
from .views import OrderDetailView

urlpatterns = [
    path('categories/', CategoryListView.as_view()),
    path('products/', ProductListView.as_view()),
    path('cart/', CartView.as_view()),
    path('cart/add/', AddToCartView.as_view()),
    path('cart/remove/', RemoveFromCartView.as_view()),
    path('order/create/', CreateOrderView.as_view()),
    path('orders/', OrderListView.as_view()),
    path('products/new/', NewArrivalsView.as_view()),
    path('products/top/', TopSellingView.as_view()),
    path('products/<int:pk>/', ProductDetailView.as_view()),
    path('create-order/', create_order),
    path("register/", register_view),
    path("login/", login_view),
    path("orders/<int:id>/", OrderDetailView.as_view()),
]