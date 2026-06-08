from django.urls import path

from . import views

urlpatterns = [
    # Homepage
    path('', views.index, name='index'),

    # Menu endpoints
    path('api/menu/', views.MenuListCreateView.as_view(), name='menu-list'),
    path('api/menu/<int:pk>/', views.MenuDetailView.as_view(), name='menu-detail'),

    # Booking endpoints
    path('api/booking/', views.BookingListCreateView.as_view(), name='booking-list'),
    path('api/booking/<int:pk>/', views.BookingDetailView.as_view(), name='booking-detail'),
]
