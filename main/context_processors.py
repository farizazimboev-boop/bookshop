from .models import Order, OrderItem
from django.core.exceptions import ObjectDoesNotExist

def ordered_items(request):
    try:
        if request.session:
            ordered_items = OrderItem.objects.filter(order=Order.objects.get(session_id=request.session.session_key))
            cart_total = 0
            for item in ordered_items:
                cart_total+=item.item.price * item.quantity
            return {"ordered_items":ordered_items,"cart_total":cart_total}
        else:
            return {"error":"Something went wrong :("}
    except ObjectDoesNotExist:
        return {"error":"No order created"}