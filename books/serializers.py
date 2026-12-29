from datetime import date

from rest_framework import serializers
from .models import Book


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Price must be greater than zero."
            )      
        return value

    def validate_published_year(self, value):
        if value > date.today().year:
            raise serializers.ValidationError(
                "Published year cannot be in future."
            )
        return value