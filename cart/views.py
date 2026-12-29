from decimal import Decimal

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.db import transaction
from django.db.models import F
from django.utils.http import url_has_allowed_host_and_scheme

from products.models import Product
from orders.models import Order, OrderItem


def _get_cart(request):
    """Return a clean {product_id: quantity} cart."""

    raw_cart = request.session.get('cart', {})
    clean_cart = {}

    if isinstance(raw_cart, dict):
        for raw_id, raw_quantity in raw_cart.items():
            try:
                product_id = int(raw_id)
                quantity = int(raw_quantity)
            except (TypeError, ValueError):
                continue

            if product_id > 0 and quantity > 0:
                clean_cart[str(product_id)] = quantity

    return clean_cart


def _get_wishlist(request):
    """Return unique positive product IDs."""

    raw_items = request.session.get('wishlist', [])

    if not isinstance(raw_items, (list, tuple, set)):
        return []

    clean_items = []

    for item in raw_items:
        try:
            product_id = int(item)
        except (TypeError, ValueError):
            continue

        if product_id > 0 and str(product_id) not in clean_items:
            clean_items.append(str(product_id))

    return clean_items


def _safe_return(request):
    """Prevent redirects to external websites."""

    referer = request.META.get('HTTP_REFERER')

    if referer and url_has_allowed_host_and_scheme(
        url=referer,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure()
    ):
        return redirect(referer)

    return redirect('cart_view')


def _get_available_cart_items(request):
    """Build cart items using current product stock and prices."""

    cart = _get_cart(request)

    cart_items = []
    valid_cart = {}
    total = Decimal('0.00')

    products = Product.objects.filter(
        id__in=cart.keys(),
        is_active=True
    )

    for product in products:

        quantity = min(
            cart[str(product.id)],
            product.stock
        )

        if quantity <= 0:
            continue

        subtotal = product.price * quantity
        total += subtotal

        valid_cart[str(product.id)] = quantity

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal,
        })

    if valid_cart != cart:
        request.session['cart'] = valid_cart
        request.session.modified = True

    return cart_items, total


def cart_add(request, product_id):
    if request.method != 'POST':
        messages.warning(
            request,
            'Please use the Add to Cart button.'
        )
        return _safe_return(request)

    product = get_object_or_404(
        Product,
        id=product_id,
        is_active=True
    )

    cart = _get_cart(request)
    key = str(product_id)

    try:
        quantity = int(request.POST.get('quantity', 1))
    except (TypeError, ValueError):
        quantity = 1

    if quantity < 1:
        messages.warning(
            request,
            'Please select a valid quantity.'
        )
        return _safe_return(request)

    current_qty = cart.get(key, 0)
    new_qty = current_qty + quantity

    if product.stock <= 0:
        messages.warning(
            request,
            'This product is currently out of stock.'
        )

    elif new_qty > product.stock:
        messages.warning(
            request,
            f'Only {product.stock} unit(s) are available. '
            f'You already have {current_qty} in your cart.'
        )

    else:
        cart[key] = new_qty

        request.session['cart'] = cart
        request.session.modified = True

        messages.success(
            request,
            f'{quantity} unit(s) of {product.name} '
            'added to your cart!'
        )

    return _safe_return(request)

    
def cart_view(request):

    cart_items, total = _get_available_cart_items(request)

    return render(request, 'cart/cart.html', {
        'cart_items': cart_items,
        'total': total,
    })


def cart_remove(request, product_id):

    if request.method == 'POST':

        cart = _get_cart(request)

        cart.pop(str(product_id), None)

        request.session['cart'] = cart
        request.session.modified = True

        messages.success(
            request,
            'Item removed from cart.'
        )

    else:

        messages.warning(
            request,
            'Please use the Remove button.'
        )

    return redirect('cart_view')


def cart_update(request, product_id):

    if request.method != 'POST':
        return redirect('cart_view')

    cart = _get_cart(request)

    product = get_object_or_404(
        Product,
        id=product_id,
        is_active=True
    )

    try:
        quantity = int(request.POST.get('quantity', 1))
    except (ValueError, TypeError):
        quantity = 0

    if quantity <= 0:

        cart.pop(str(product_id), None)

        messages.info(
            request,
            'Item removed from cart.'
        )

    elif quantity > product.stock:

        messages.warning(
            request,
            f'Only {product.stock} unit(s) of '
            f'{product.name} are available.'
        )

    else:

        cart[str(product_id)] = quantity

        messages.success(
            request,
            'Cart quantity updated.'
        )

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart_view')


def wishlist_view(request):

    wishlist = _get_wishlist(request)

    products = Product.objects.filter(
        id__in=wishlist,
        is_active=True
    )

    return render(
        request,
        'cart/wishlist.html',
        {'products': products}
    )


def wishlist_add(request, product_id):

    if request.method != 'POST':

        messages.warning(
            request,
            'Please use the Wishlist button.'
        )

        return _safe_return(request)

    product = get_object_or_404(
        Product,
        id=product_id,
        is_active=True
    )

    wishlist = _get_wishlist(request)
    key = str(product_id)

    if key not in wishlist:

        wishlist.append(key)

        request.session['wishlist'] = wishlist
        request.session.modified = True

        messages.success(
            request,
            f'{product.name} added to your wishlist!'
        )

    else:

        messages.info(
            request,
            f'{product.name} is already in your wishlist.'
        )

    return _safe_return(request)


def wishlist_remove(request, product_id):

    if request.method == 'POST':

        wishlist = _get_wishlist(request)

        request.session['wishlist'] = [
            item for item in wishlist
            if item != str(product_id)
        ]

        request.session.modified = True

        messages.success(
            request,
            'Item removed from wishlist.'
        )

    else:

        messages.warning(
            request,
            'Please use the Remove button.'
        )

    return redirect('wishlist')


@login_required(login_url='login')
def checkout(request):

    cart = _get_cart(request)

    if not cart:

        messages.warning(
            request,
            'Your cart is empty.'
        )

        return redirect('cart_view')

    if request.method == 'POST':

        full_name = request.POST.get(
            'full_name', ''
        ).strip()

        email = request.POST.get(
            'email', ''
        ).strip()

        phone = request.POST.get(
            'phone', ''
        ).strip()

        address = request.POST.get(
            'address', ''
        ).strip()

        city = request.POST.get(
            'city', ''
        ).strip()

        state = request.POST.get(
            'state', ''
        ).strip()

        pincode = request.POST.get(
            'pincode', ''
        ).strip()

        if not all([
            full_name,
            email,
            phone,
            address,
            city,
            state,
            pincode
        ]):

            messages.error(
                request,
                'Please fill in all fields.'
            )

        elif len(full_name) > 150:

            messages.error(
                request,
                'Name is too long.'
            )

        elif len(email) > 254:

            messages.error(
                request,
                'Email address is too long.'
            )

        elif len(phone) != 10 or not phone.isdigit():

            messages.error(
                request,
                'Enter a valid 10-digit phone number.'
            )

        elif len(pincode) != 6 or not pincode.isdigit():

            messages.error(
                request,
                'Enter a valid 6-digit PIN code.'
            )

        elif len(city) > 100 or len(state) > 100:

            messages.error(
                request,
                'City or state name is too long.'
            )

        else:

            try:

                validate_email(email)

                with transaction.atomic():

                    product_ids = sorted(
                        int(pid) for pid in cart.keys()
                    )

                    products = Product.objects.filter(
                        id__in=product_ids,
                        is_active=True
                    ).order_by('id')

                    product_map = {
                        product.id: product
                        for product in products
                    }

                    cart_items = []
                    total = Decimal('0.00')

                    if len(product_map) != len(product_ids):

                        raise ValueError(
                            'A product in your cart is no longer available.'
                        )

                    for product_id in product_ids:

                        product = product_map[product_id]
                        quantity = cart[str(product_id)]

                        if quantity <= 0:

                            raise ValueError(
                                'Invalid product quantity.'
                            )

                        if quantity > product.stock:

                            raise ValueError(
                                f'Only {product.stock} unit(s) of '
                                f'{product.name} are available.'
                            )

                        subtotal = product.price * quantity
                        total += subtotal

                        cart_items.append({
                            'product': product,
                            'quantity': quantity,
                        })

                    if not cart_items:

                        raise ValueError(
                            'Your cart is empty.'
                        )

                    order = Order.objects.create(
                        user=request.user,
                        full_name=full_name,
                        email=email,
                        phone=phone,
                        address=address,
                        city=city,
                        state=state,
                        pincode=pincode,
                        total_amount=total,
                    )

                    for item in cart_items:

                        product = item['product']
                        quantity = item['quantity']

                        updated = Product.objects.filter(
                            pk=product.pk,
                            is_active=True,
                            stock__gte=quantity
                        ).update(
                            stock=F('stock') - quantity
                        )

                        if updated != 1:

                            raise ValueError(
                                f'Insufficient stock for '
                                f'{product.name}. Please review your cart.'
                            )

                        OrderItem.objects.create(
                            order=order,
                            product=product,
                            product_name=product.name,
                            price=product.price,
                            quantity=quantity,
                        )

                request.session['cart'] = {}
                request.session.modified = True

                messages.success(
                    request,
                    'Your order has been placed successfully!'
                )

                return redirect(
                    'order_success',
                    order_id=order.id
                )

            except ValidationError:

                messages.error(
                    request,
                    'Please enter a valid email address.'
                )

            except ValueError as error:

                messages.error(
                    request,
                    str(error)
                )

    cart_items, total = _get_available_cart_items(request)

    if not cart_items:

        messages.warning(
            request,
            'Your cart has no available products.'
        )

        return redirect('cart_view')

    return render(
        request,
        'cart/checkout.html',
        {
            'cart_items': cart_items,
            'total': total,
        }
    )


@login_required(login_url='login')
def order_success(request, order_id):

    order = (
        Order.objects.filter(
            id=order_id,
            user=request.user
        )
        .prefetch_related('items__product')
        .first()
    )

    if not order:

        messages.warning(
            request,
            'Order not found for your account.'
        )

        return redirect('order_history')

    return render(
        request,
        'cart/order_success.html',
        {
            'order': order,
        }
    )