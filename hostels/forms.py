from django import forms
from .models import Hostel, Room


class HostelForm(forms.ModelForm):
    class Meta:
        model = Hostel
        fields = [
            "name",
            "description",
            "location",
            "price_per_month",
            "available_rooms",
            "image",
        ]

class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = [
            "hostel",
            "room_number",
            "room_type",
            "status",
        ]