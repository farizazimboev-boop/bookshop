from .models import Order, OrderItem

def get_cart_items(order_id):
    order = Order.objects.get(id=order_id)
    products = OrderItem.objects.filter(order=order)
    return products