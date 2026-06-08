import logging

from django.shortcuts import render
from rest_framework import generics, permissions
from rest_framework.request import Request
from rest_framework.response import Response

from .models import Menu, Booking
from .serializers import MenuSerializer, BookingSerializer

logger = logging.getLogger(__name__)


def index(request: Request):
    """Serve the Little Lemon restaurant homepage."""
    return render(request, 'restaurant/index.html')


class MenuListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/menu/  — list all menu items (public)
    POST /api/menu/  — create a menu item (auth required)
    """

    queryset = Menu.objects.all()
    serializer_class = MenuSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]


class MenuDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/menu/{id}/  — retrieve a menu item (public)
    PUT    /api/menu/{id}/  — full update (auth required)
    PATCH  /api/menu/{id}/  — partial update (auth required)
    DELETE /api/menu/{id}/  — delete (auth required)
    """

    queryset = Menu.objects.all()
    serializer_class = MenuSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]


class BookingListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/booking/  — list all bookings (auth required)
    POST /api/booking/  — create a booking (auth required)
    """

    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]


class BookingDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/booking/{id}/  — retrieve a booking (auth required)
    PUT    /api/booking/{id}/  — full update (auth required)
    PATCH  /api/booking/{id}/  — partial update (auth required)
    DELETE /api/booking/{id}/  — delete (auth required)
    """

    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]
