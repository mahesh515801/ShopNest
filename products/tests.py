from django.test import TestCase
from django.urls import reverse

from .models import Category, Product


class ProductListTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.electronics = Category.objects.create(name='Electronics')
        cls.books = Category.objects.create(name='Books')
        cls.phone = Product.objects.create(
            category=cls.electronics,
            name='Smart Phone',
            slug='smart-phone',
            description='A device with an excellent camera',
            price='25000.00',
            stock=5,
            is_active=True,
        )
        cls.book = Product.objects.create(
            category=cls.books,
            name='Python Guide',
            slug='python-guide',
            description='Learn programming fundamentals',
            price='500.00',
            stock=10,
            is_active=True,
        )
        cls.inactive = Product.objects.create(
            category=cls.electronics,
            name='Old Phone',
            slug='old-phone',
            description='Discontinued model',
            price='1000.00',
            stock=0,
            is_active=False,
        )

    def test_search_matches_product_name(self):
        response = self.client.get(reverse('product_list'), {'q': 'smart'})
        self.assertContains(response, 'Smart Phone')
        self.assertNotContains(response, 'Python Guide')

    def test_search_matches_description(self):
        response = self.client.get(reverse('product_list'), {'q': 'camera'})
        self.assertContains(response, 'Smart Phone')
        self.assertNotContains(response, 'Python Guide')

    def test_search_matches_category_name(self):
        response = self.client.get(reverse('product_list'), {'q': 'electronics'})
        self.assertContains(response, 'Smart Phone')
        self.assertNotContains(response, 'Python Guide')

    def test_category_filter_and_sort_are_applied_together(self):
        response = self.client.get(
            reverse('product_list'),
            {'category': self.electronics.slug, 'sort': 'price_low'},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(list(response.context['products']), [self.phone])

    def test_inactive_products_are_not_listed(self):
        response = self.client.get(reverse('product_list'))
        self.assertNotContains(response, 'Old Phone')
