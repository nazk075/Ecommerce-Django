from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from cart.models import Cart, CartItem
from .models import Order, OrderItem

@login_required
def checkout(request):
    cart = Cart.objects.filter(user=request.user).first()
    if not cart:
        return redirect('cart')

    items = CartItem.objects.filter(cart=cart)
    if not items.exists():
        return redirect('cart')

    total = sum(item.product.price * item.quantity for item in items)

    order = Order.objects.create(
        user=request.user,
        total=total,
        status='Pending'
    )

    for item in items:
        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity
        )
        item.product.stock -= item.quantity
        item.product.save()

    items.delete()

    return redirect('orders')


@login_required
def orders_view(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'orders.html', {'orders': orders})
