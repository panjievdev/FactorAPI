
from rest_framework import serializers
from .models import Book, Category

class MessageSerializer(serializers.Serializer):
    message = serializers.CharField()

class BookSerializer(serializers.ModelSerializer):
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',
        write_only=True
    )

    class Meta:
        model = Book
        fields = [
            'id', 'title', 'author', 'page', 'description',
            'created_at', 'amount', 'category_id', 'photo', 'money_type'
        ]
        read_only_fields = ['id', 'created_at']



