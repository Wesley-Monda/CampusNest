from django.contrib import admin

from .models import Hostel, Room


class RoomInline(admin.TabularInline):
    model = Room
    extra = 0


@admin.register(Hostel)
class HostelAdmin(admin.ModelAdmin):
    list_display = ("name", "owner", "location", "price_per_month", "available_rooms")
    list_filter = ("location",)
    search_fields = ("name", "location", "owner__username")
    inlines = [RoomInline]


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ("room_number", "hostel", "room_type", "status")
    list_filter = ("status", "room_type", "hostel")
    search_fields = ("room_number", "hostel__name")
