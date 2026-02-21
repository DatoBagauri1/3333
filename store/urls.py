from django.urls import path

from .views import (
    CategoryListCreateView,
    ProductListCreateView,
    ProductRetrieveUpdateDestroyView,
    ProductReviewListCreateView,
    ReviewDestroyView,
    TagDestroyView,
    TagListCreateView,
)

urlpatterns = [
    path("products/", ProductListCreateView.as_view(), name="product-list-create"),
    path("products/<int:pk>/", ProductRetrieveUpdateDestroyView.as_view(), name="product-detail"),
    path("tags/", TagListCreateView.as_view(), name="tag-list-create"),
    path("tags/<int:pk>/", TagDestroyView.as_view(), name="tag-destroy"),
    path("categories/", CategoryListCreateView.as_view(), name="category-list-create"),
    path(
        "products/<int:product_id>/reviews/",
        ProductReviewListCreateView.as_view(),
        name="product-review-list-create",
    ),
    path("reviews/<int:pk>/", ReviewDestroyView.as_view(), name="review-destroy"),
]
