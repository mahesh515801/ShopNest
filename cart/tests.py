from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from products.models import Category, Product


class CartAndWishlistTests(TestCase):

    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='shopper',
            password='test-password-123'
        )

        self.category = Category.objects.create(
            name='Accessories'
        )

        self.product = Product.objects.create(
            category=self.category,
            name='Canvas Bag',
            slug='canvas-bag',
            description='A durable bag',
            price='499.00',
            stock=3,
            is_active=True
        )

    def test_add_to_cart_requires_post(self):
        response = self.client.get(
            reverse('cart_add', args=[self.product.id])
        )

        self.assertEqual(response.status_code, 302)
        self.assertNotIn(
            str(self.product.id),
            self.client.session.get('cart', {})
        )

    def test_add_to_cart_respects_stock(self):
        url = reverse('cart_add', args=[self.product.id])

        for _ in range(4):
            self.client.post(url)

        self.assertEqual(
            self.client.session['cart'][str(self.product.id)],
            3
        )

    def test_add_selected_quantity_to_cart(self):
        response = self.client.post(
            reverse('cart_add', args=[self.product.id]),
            {'quantity': '2'}
        )

        self.assertEqual(response.status_code, 302)

        self.assertEqual(
            self.client.session['cart'][str(self.product.id)],
            2
        )

    def test_add_quantity_above_stock_is_rejected(self):
        self.client.post(
            reverse('cart_add', args=[self.product.id]),
            {'quantity': '4'}
        )

        self.assertNotIn(
            str(self.product.id),
            self.client.session.get('cart', {})
        )

    def test_cart_update_rejects_quantity_above_stock(self):
        session = self.client.session
        session['cart'] = {str(self.product.id): 1}
        session.save()

        self.client.post(
            reverse('cart_update', args=[self.product.id]),
            {'quantity': '4'}
        )

        self.assertEqual(
            self.client.session['cart'][str(self.product.id)],
            1
        )

    def test_cart_remove_requires_post(self):
        session = self.client.session
        session['cart'] = {str(self.product.id): 1}
        session.save()

        url = reverse('cart_remove', args=[self.product.id])

        self.client.get(url)

        self.assertIn(
            str(self.product.id),
            self.client.session['cart']
        )

        self.client.post(url)

        self.assertNotIn(
            str(self.product.id),
            self.client.session['cart']
        )

    def test_wishlist_add_is_post_only_and_deduplicated(self):
        url = reverse('wishlist_add', args=[self.product.id])

        self.client.get(url)

        self.assertEqual(
            self.client.session.get('wishlist', []),
            []
        )

        self.client.post(url)
        self.client.post(url)

        self.assertEqual(
            self.client.session['wishlist'],
            [str(self.product.id)]
        )

    def test_wishlist_remove_requires_post(self):
        session = self.client.session
        session['wishlist'] = [str(self.product.id)]
        session.save()

        url = reverse(
            'wishlist_remove',
            args=[self.product.id]
        )

        self.client.get(url)

        self.assertIn(
            str(self.product.id),
            self.client.session['wishlist']
        )

        self.client.post(url)

        self.assertNotIn(
            str(self.product.id),
            self.client.session['wishlist']
        )