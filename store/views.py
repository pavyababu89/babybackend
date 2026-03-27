from rest_framework.generics import ListAPIView
from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Cart, CartItem, Product
from .serializers import CartSerializer
from .models import Order
from .serializers import OrderSerializer
from rest_framework import generics
from .models import Product
from .serializers import ProductSerializer
from rest_framework.generics import RetrieveAPIView
import razorpay
from django.conf import settings
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.contrib.auth import authenticate




class CategoryListView(ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class ProductListView(ListAPIView):
    serializer_class = ProductSerializer

    def get_queryset(self):
        queryset = Product.objects.all() 

        # 👉 Filter by category
        category_id = self.request.query_params.get('category')

        if category_id:
            queryset = queryset.filter(category_id=category_id)

        return queryset

# 🛒 Create or Get Cart
class CartView(APIView):
    def get(self, request):
        user = request.query_params.get('user')

        cart, created = Cart.objects.get_or_create(user=user)
        serializer = CartSerializer(cart)
        return Response(serializer.data)


# ➕ Add to Cart
class AddToCartView(APIView):
    def post(self, request):
        user = request.data.get('user')
        product_id = request.data.get('product_id')
        quantity = int(request.data.get('quantity', 1))   # ✅ FIX

        cart, _ = Cart.objects.get_or_create(user=user)
        product = Product.objects.get(id=product_id)

        cart_item = CartItem.objects.filter(
            cart=cart,
            product=product
        ).first()

        if cart_item:
            cart_item.quantity += quantity
            cart_item.save()
        else:
            CartItem.objects.create(
                cart=cart,
                product=product,
                quantity=quantity
            )

        return Response({"message": "Added to cart"}, status=200)

# ❌ Remove from Cart
class RemoveFromCartView(APIView):
    def post(self, request):
        item_id = request.data.get('item_id')

        try:
            item = CartItem.objects.get(id=item_id)
            item.delete()
            return Response({"message": "Item removed"})
        except CartItem.DoesNotExist:
            return Response({"error": "Item not found"}, status=404)



class CreateOrderView(APIView):

    def post(self, request):
        data = request.data

        order = Order.objects.create(
            name=data.get("name"),
            address=data.get("address"),
            total_price=data.get("total")
        )

        return Response({
            "message": "Order saved successfully",
            "order_id": order.id
        }, status=201)

# 📦 Get Orders (for tracking)
class OrderListView(APIView):
    def get(self, request):
        orders = Order.objects.all().order_by('-created_at')
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)

class NewArrivalsView(generics.ListAPIView):
    serializer_class = ProductSerializer

    def get_queryset(self):
        return Product.objects.filter(is_new=True)

class TopSellingView(generics.ListAPIView):
    serializer_class = ProductSerializer

    def get_queryset(self):
        return Product.objects.filter(is_top_selling=True)

class ProductDetailView(RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

@api_view(['POST'])
def create_order(request):
    amount = int(request.data.get("amount")) * 100  # convert to paise

    order = client.order.create({
        "amount": amount,
        "currency": "INR",
        "payment_capture": "1"
    })

    return Response(order)

@api_view(['POST'])
def register_view(request):
    name = request.data.get('name')
    email = request.data.get('email')
    password = request.data.get('password')

    if User.objects.filter(username=email).exists():
        return Response({"error": "User already exists"}, status=400)

    user = User.objects.create_user(
        username=email,
        email=email,
        password=password,
        first_name=name
    )

    return Response({"message": "User registered successfully"})

@api_view(['POST'])
def login_view(request):
    email = request.data.get('email')
    password = request.data.get('password')

    user = authenticate(username=email, password=password)

    if user:
        return Response({"message": "Login successful"})
    else:
        return Response({"error": "Invalid credentials"}, status=400)

class OrderDetailView(APIView):
    def get(self, request, id):
        order = Order.objects.get(id=id)
        serializer = OrderSerializer(order)
        return Response(serializer.data)