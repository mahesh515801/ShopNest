from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from .models import Order


# =========================
# ORDER HISTORY
# =========================

@login_required
def order_history(request):
    orders = Order.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(request, 'orders/order_history.html', {
        'orders': orders
    })


# =========================
# ORDER DETAIL
# =========================

@login_required
def order_detail(request, order_number):
    order = get_object_or_404(
        Order,
        order_number=order_number,
        user=request.user
    )

    return render(request, 'orders/order_detail.html', {
        'order': order
    })


# =========================
# MY ACCOUNT
# =========================

@login_required
def my_account(request):

    user = request.user

    orders = Order.objects.filter(
        user=user
    ).order_by('-created_at')

    total_orders = orders.count()

    total_spent = orders.aggregate(
        total=Sum('total_amount')
    )['total'] or 0

    recent_orders = orders[:5]

    return render(request, 'orders/my_account.html', {
        'user_profile': user,
        'total_orders': total_orders,
        'total_spent': total_spent,
        'recent_orders': recent_orders,
    })