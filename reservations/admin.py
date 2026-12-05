from django.contrib import admin

from .models import Reservation


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ("student", "room", "booking_date", "status")
    list_filter = ("status", "booking_date")
    search_fields = ("student__username", "room__room_number", "room__hostel__name")
    readonly_fields = ("booking_date",)
