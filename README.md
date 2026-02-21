# E-commerce Backend API (Django + DRF)

This project is a complete Django 5 + Django REST Framework backend API for a simple e-commerce domain.

## Tech Stack

- Django 5
- Django REST Framework
- SQLite (default)
- GenericAPIView + Mixins (no ViewSets)

## Project Structure

```text
ecommerce_api/
|-- ecommerce_api/
|   |-- __init__.py
|   |-- asgi.py
|   |-- settings.py
|   |-- urls.py
|   `-- wsgi.py
|-- store/
|   |-- migrations/
|   |   |-- __init__.py
|   |   `-- 0001_initial.py
|   |-- __init__.py
|   |-- admin.py
|   |-- apps.py
|   |-- models.py
|   |-- serializers.py
|   |-- tests.py
|   |-- urls.py
|   `-- views.py
|-- manage.py
|-- README.md
`-- requirements.txt
```

## Setup

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Authentication

DRF is configured with:

- `SessionAuthentication`
- `BasicAuthentication`

Reviews create/delete endpoints require authentication.

## API Endpoints

### Products

- `POST /api/products/` create product
- `GET /api/products/` list products
- `GET /api/products/<id>/` retrieve product
- `PATCH /api/products/<id>/` partial update product
- `DELETE /api/products/<id>/` delete product

Product list supports:

- `?category=<category_id>`
- `?tag=<tag_id>`
- `?ordering=created_at`
- `?ordering=-created_at`
- `?ordering=price`
- `?ordering=-price`

### Tags

- `POST /api/tags/` create tag
- `GET /api/tags/` list tags
- `DELETE /api/tags/<id>/` delete tag

### Categories

- `POST /api/categories/` create category
- `GET /api/categories/` list categories

### Reviews

- `POST /api/products/<product_id>/reviews/` create review for product (auth required)
- `GET /api/products/<product_id>/reviews/` list reviews for product
- `DELETE /api/reviews/<id>/` delete review (auth required)

## Validation Highlights

- Category:
  - parent cannot be self
  - circular parent chains are blocked
- Tag:
  - name cannot be blank
- Product:
  - price must be `>= 0`
  - stock quantity must be `>= 0`
  - category must exist
- Review:
  - rating must be between `1` and `5`
  - one review per user per product (serializer + DB unique constraint)

## Admin

All models are registered in Django admin:

- Category
- Tag
- Product
- Review

## Run Tests

```bash
python manage.py test
```
