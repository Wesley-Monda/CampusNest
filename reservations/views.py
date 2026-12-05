from django.shortcuts import render
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
)

from .models import Reservation
from .forms import ReservationForm, ReservationStatusForm
from hostels.models import Room

# Create your views here.
class ReservationListView(LoginRequiredMixin, ListView):
    model = Reservation
    template_name = "reservations/reservation_list.html"
    context_object_name = "reservations"

    def get_queryset(self):
        return Reservation.objects.filter(
            student=self.request.user
        )

class ReservationDetailView(LoginRequiredMixin, DetailView):
    model = Reservation
    template_name = "reservations/reservation_detail.html"
    context_object_name = "reservation"

class ReservationCreateView(LoginRequiredMixin, CreateView):
    model = Reservation
    form_class = ReservationForm
    template_name = "reservations/reservation_form.html"
    success_url = reverse_lazy("reservation_list")

    def form_valid(self, form):
        form.instance.student = self.request.user
        return super().form_valid(form)

class ReservationUpdateView(LoginRequiredMixin, UpdateView):
    model = Reservation
    form_class = ReservationStatusForm
    template_name = "reservations/reservation_form.html"
    success_url = reverse_lazy("reservation_list")

    def form_valid(self, form):
        reservation = form.save(commit=False)

        room = reservation.room

        if reservation.status == Reservation.Status.APPROVED:
            room.status = Room.Status.RESERVED
            room.save()

        elif reservation.status == Reservation.Status.REJECTED:
            room.status = Room.Status.AVAILABLE
            room.save()

        reservation.save()

        return super().form_valid(form)
