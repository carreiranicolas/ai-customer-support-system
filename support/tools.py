from orders.models import Order, RefundRequest
from django.utils import timezone

# "Tools are functions. It will be used by the agent to execute tasks"

# AI agents needs a tool description to understand which tool to call

def get_order_details(order_id):
    try:
        order = Order.objects.get(id=order_id)
        return {
            "order_id": order.id,
            "product_name": order.product_name,
            "amount": str(order.amount),
            "status": order.status,
            "carrier": order.carrier,
            "tracking_number": order.tracking_number,
            "delivery_adress": order.delivery,
            "ordered_on": order.created_at.strftime("%d %b %Y"), # return like 29 Oct 2026
            "days_since_order": (timezone.now() - order.created_at).days
        }   
    except Order.DoesNotExist:
        return {"error": f"Order #{order_id} not found!"}

def get_refund_history(user_id):
    refunds = RefundRequest.objects.filter(user_id=user_id).order_by("-created_at")

    history = []
    for refund in refunds:
        history.append({
            "order_id": refund.order.id,
            "product": refund.order.product_name,
            "reason": refund.reason,
            "status": refund.status,
            "requested_on": refund.created_at.strftime("%d %b %Y"), # returns 29 Oct 2026

        })

    return {
        "total_refund_request": len(history),
        "history": history
    }
