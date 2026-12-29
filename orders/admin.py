from decimal import Decimal

from django.contrib import admin
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

    readonly_fields = (
        'product_name',
        'price',
        'quantity',
        'subtotal',
    )

    def subtotal(self, obj):
        if obj is None:
            return Decimal('0.00')

        if obj.price is None or obj.quantity is None:
            return Decimal('0.00')

        return obj.price * obj.quantity

    subtotal.short_description = 'Subtotal'


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    list_display = (
        'order_number',
        'full_name',
        'email',
        'total_amount',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'created_at',
    )

    search_fields = (
        'order_number',
        'full_name',
        'email',
        'phone',
    )

    list_editable = ('status',)

    readonly_fields = (
        'order_number',
        'created_at',
    )

    ordering = ('-created_at',)

    date_hierarchy = 'created_at'

    inlines = [OrderItemInline]


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):

    list_display = (
        'order',
        'product_name',
        'price',
        'quantity',
    )

    search_fields = (
        'order__order_number',
        'product_name',
    )