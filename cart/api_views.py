from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from .models import Cart, CartItem
from products.models import Product
from .serializers import CartSerializer
import requests

TELEGRAM_TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = "YOUR_GROUP_CHAT_ID"

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def cart_detail(request):
    cart, created = Cart.objects.get_or_create(user=request.user, is_active=True)
    serializer = CartSerializer(cart)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def add_to_cart(request):
    product_id = request.data.get("product_id")
    product = Product.objects.get(id=product_id)
    cart, created = Cart.objects.get_or_create(user=request.user, is_active=True)
    item, created = CartItem.objects.get_or_create(cart=cart, product=product, price=product.price)
    item.quantity += 1
    item.save()
    return Response({"message": "Added to cart"}, status=status.HTTP_201_CREATED)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def buy_cart(request):
    cart = Cart.objects.get(user=request.user, is_active=True)
    message = f"📦 Yangi buyurtma!\n👤 User: {request.user.username}\n🛍 Mahsulotlar:\n"
    total_sum = 0
    for i, item in enumerate(cart.items.all(), start=1):
        message += f"{i}) {item.product.name} — {item.quantity} dona = {item.total} so‘m\n"
        total_sum += item.total
    message += f"💳 Umumiy: {total_sum} so‘m"

    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": message})

    cart.is_active = False
    cart.save()
    Cart.objects.create(user=request.user, is_active=True)
    return Response({"message": "Order sent to Telegram"})
