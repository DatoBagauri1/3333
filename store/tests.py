from decimal import Decimal

from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Category, Product, Review


class ReviewAPITestCase(APITestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="tester",
            password="pass12345",
        )
        self.category = Category.objects.create(name="Electronics")
        self.product = Product.objects.create(
            name="Phone",
            description="Smartphone",
            price=Decimal("499.99"),
            stock_quantity=10,
            category=self.category,
        )

    def test_authenticated_user_can_create_review_once(self):
        self.client.login(username="tester", password="pass12345")
        url = reverse(
            "product-review-list-create",
            kwargs={"product_id": self.product.id},
        )

        first_payload = {"text": "Great product", "rating": 5}
        second_payload = {"text": "Second review", "rating": 4}

        first_response = self.client.post(url, first_payload, format="json")
        second_response = self.client.post(url, second_payload, format="json")

        self.assertEqual(first_response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(second_response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Review.objects.count(), 1)


class ProductFilteringTestCase(APITestCase):
    def setUp(self):
        self.category1 = Category.objects.create(name="Books")
        self.category2 = Category.objects.create(name="Games")
        Product.objects.create(
            name="Book A",
            description="A book",
            price=Decimal("10.00"),
            stock_quantity=5,
            category=self.category1,
        )
        Product.objects.create(
            name="Game A",
            description="A game",
            price=Decimal("50.00"),
            stock_quantity=3,
            category=self.category2,
        )

    def test_filter_products_by_category(self):
        url = reverse("product-list-create")
        response = self.client.get(url, {"category": self.category1.id})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["category"], self.category1.id)
