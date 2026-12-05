from django.contrib.auth.models import User
from django.db import models

from hostels.models import Room


class Reservation(models.Model):
    """A student's request to book a room."""

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="reservations",
    )
    room = models.ForeignKey(
        Room,
        on_delete=models.CASCADE,
        related_name="reservations",
    )
    booking_date = models.DateField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
    )

    class Meta:
        ordering = ["-booking_date", "-pk"]

    def __str__(self):
        return f"{self.student.username} — {self.room} ({self.get_status_display()})"
