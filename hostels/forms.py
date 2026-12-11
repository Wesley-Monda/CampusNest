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
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. Maple House",
                }
            ),
            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Describe amenities, security, distance to campus, Wi-Fi, water, etc.",
                }
            ),
            "location": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. Gate B, Juja",
                }
            ),
            "price_per_month": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. 12000",
                    "min": "0",
                }
            ),
            "available_rooms": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": "0",
                }
            ),
            "image": forms.ClearableFileInput(
                attrs={
                    "class": "form-control",
                }
            ),
        }


class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = [
            "hostel",
            "room_number",
            "room_type",
            "status",
            "image",
        ]
        widgets = {
            "hostel": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
            "room_number": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. A1, B04",
                }
            ),
            "room_type": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
            "status": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
            "image": forms.ClearableFileInput(
                attrs={
                    "class": "form-control",
                }
            ),
        }