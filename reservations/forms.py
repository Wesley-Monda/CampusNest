from django import forms
from .models import Reservation


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ["room"]


class ReservationStatusForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ["status"]