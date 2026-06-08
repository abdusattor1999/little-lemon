from django.db import models


class Menu(models.Model):
    """Represents a menu item available at Little Lemon restaurant."""

    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(default='')
    inventory = models.IntegerField()

    class Meta:
        ordering = ['name']

    def __str__(self) -> str:
        return f'{self.name} (${self.price})'


class Booking(models.Model):
    """Represents a table booking at Little Lemon restaurant."""

    name = models.CharField(max_length=255)
    no_of_guests = models.IntegerField()
    booking_date = models.DateTimeField()

    class Meta:
        ordering = ['booking_date']

    def __str__(self) -> str:
        return f'{self.name} — {self.booking_date.strftime("%Y-%m-%d %H:%M")} ({self.no_of_guests} guests)'
