from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.db import models


class Hostel(models.Model):
    """A student hostel listed by an owner."""

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="hostels",
    )
    name = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=255)
    price_per_month = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
    )
    available_rooms = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to="hostels/", blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Room(models.Model):
    """A bookable room inside a hostel."""

    class RoomType(models.TextChoices):
        SINGLE = "single", "Single"
        DOUBLE = "double", "Double"
        SHARED = "shared", "Shared"

    class Status(models.TextChoices):
        AVAILABLE = "available", "Available"
        RESERVED = "reserved", "Reserved"
        OCCUPIED = "occupied", "Occupied"

    hostel = models.ForeignKey(
        Hostel,
        on_delete=models.CASCADE,
        related_name="rooms",
    )
    room_number = models.CharField(max_length=20)
    room_type = models.CharField(max_length=20, choices=RoomType.choices)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.AVAILABLE,
    )
    image = models.ImageField(
        upload_to="rooms/",
        blank=True,
        null=True,
     )

    class Meta:
        ordering = ["hostel", "room_number"]
        constraints = [
            models.UniqueConstraint(
                fields=["hostel", "room_number"],
                name="unique_room_number_per_hostel",
            )
        ]

    def __str__(self):
        return f"{self.hostel.name} — Room {self.room_number}"
