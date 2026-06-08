from rest_framework import serializers

from .models import Menu, Booking


class MenuSerializer(serializers.ModelSerializer):
    """Serializer for Menu model."""

    class Meta:
        model = Menu
        fields = ['id', 'name', 'price', 'description', 'inventory']


class BookingSerializer(serializers.ModelSerializer):
    """Serializer for Booking model."""

    class Meta:
        model = Booking
        fields = ['id', 'name', 'no_of_guests', 'booking_date']
