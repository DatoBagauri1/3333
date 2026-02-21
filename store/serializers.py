from rest_framework import serializers

from .models import Category, Product, Review, Tag


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "description", "parent"]

    def validate(self, attrs):
        instance = self.instance
        parent = attrs.get("parent")

        if instance and "parent" not in attrs:
            parent = instance.parent

        if instance and parent and parent.pk == instance.pk:
            raise serializers.ValidationError(
                {"parent": "A category cannot be its own parent."}
            )

        # Prevent circular references by walking up the parent chain.
        if instance and parent:
            current_parent = parent
            while current_parent:
                if current_parent.pk == instance.pk:
                    raise serializers.ValidationError(
                        {"parent": "Circular category parenting is not allowed."}
                    )
                current_parent = current_parent.parent

        return attrs


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ["id", "name"]

    def validate_name(self, value):
        if not value.strip():
            raise serializers.ValidationError("Tag name cannot be blank.")
        return value


class ProductSerializer(serializers.ModelSerializer):
    category = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all())
    tags = serializers.PrimaryKeyRelatedField(
        queryset=Tag.objects.all(),
        many=True,
        required=False,
    )

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "description",
            "price",
            "stock_quantity",
            "category",
            "tags",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]

    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError("Price must be greater than or equal to 0.")
        return value

    def validate_stock_quantity(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "Stock quantity must be greater than or equal to 0."
            )
        return value


class ReviewSerializer(serializers.ModelSerializer):
    product = serializers.PrimaryKeyRelatedField(read_only=True)
    user = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Review
        fields = ["id", "product", "user", "text", "rating", "created_at"]
        read_only_fields = ["id", "product", "user", "created_at"]

    def validate_rating(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("Rating must be between 1 and 5.")
        return value

    def validate(self, attrs):
        request = self.context.get("request")
        product = self.context.get("product")

        if self.instance is None and request and request.user.is_authenticated and product:
            if Review.objects.filter(user=request.user, product=product).exists():
                raise serializers.ValidationError(
                    "You have already reviewed this product."
                )

        return attrs

    def create(self, validated_data):
        request = self.context["request"]
        product = self.context["product"]
        validated_data["user"] = request.user
        validated_data["product"] = product
        return super().create(validated_data)
