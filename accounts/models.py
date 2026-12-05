from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    """Extra account data for a student or a hostel owner."""

    class Role(models.TextChoices):
        STUDENT = "student", "Student"
        HOSTEL_OWNER = "hostel_owner", "Hostel Owner"

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.STUDENT,
    )

    class Meta:
        ordering = ["user__username"]

    def __str__(self):
        return f"{self.user.username} ({self.get_role_display()})"
