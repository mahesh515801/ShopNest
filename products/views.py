from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.core.paginator import Paginator

from .models import Product, Category


def get_cart_quantity(request, product_id):
    cart = request.session.get('cart', {})

    if not isinstance(cart, dict):
        return 0

    try:
        quantity = int(cart.get(str(product_id), 0))
        return max(quantity, 0)
    except (TypeError, ValueError):
        return 0


def home(request):
    products = Product.objects.filter(
        is_active=True
    ).select_related(
        'category'
    ).order_by('-created_at')[:8]

    categories = Category.objects.all().order_by('name')

    for product in products:
        product.cart_quantity = get_cart_quantity(
            request,
            product.id
        )

    return render(request, 'products/home.html', {
        'products': products,
        'categories': categories,
    })


def product_list(request):
    products = Product.objects.filter(
        is_active=True
    ).select_related('category')

    categories = Category.objects.all().order_by('name')

    query = request.GET.get('q', '').strip()[:200]
    category_slug = request.GET.get('category', '').strip()
    sort = request.GET.get('sort', '').strip()

    if query:
        products = products.filter(
            Q(name__icontains=query)
            | Q(description__icontains=query)
            | Q(category__name__icontains=query)
        )

    if category_slug:
        products = products.filter(
            category__slug=category_slug
        )

    if sort == 'price_low':
        products = products.order_by('price', 'id')

    elif sort == 'price_high':
        products = products.order_by('-price', 'id')

    else:
        products = products.order_by('-created_at', '-id')

    product_count = products.count()

    paginator = Paginator(products, 12)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    for product in page_obj:
        product.cart_quantity = get_cart_quantity(
            request,
            product.id
        )

    return render(request, 'products/product_list.html', {
        'products': page_obj,
        'categories': categories,
        'query': query,
        'selected_category': category_slug,
        'sort': sort,
        'product_count': product_count,
        'page_obj': page_obj,
        'paginator': paginator,
    })


def product_detail(request, slug):
    product = get_object_or_404(
        Product.objects.select_related('category'),
        slug=slug,
        is_active=True
    )

    product.cart_quantity = get_cart_quantity(
        request,
        product.id
    )

    related_products = Product.objects.filter(
        category=product.category,
        is_active=True
    ).exclude(
        id=product.id
    ).select_related(
        'category'
    ).order_by('-created_at')[:4]

    return render(request, 'products/product_detail.html', {
        'product': product,
        'related_products': related_products,
    })