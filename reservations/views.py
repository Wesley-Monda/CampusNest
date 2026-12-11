from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
)

from .models import Reservation
from .forms import ReservationForm, ReservationStatusForm
from hostels.models import Room
from accounts.mixins import (
    StudentRequiredMixin,
    OwnerRequiredMixin,
)
from accounts.models import Profile


class ReservationListView(LoginRequiredMixin, ListView):
    model = Reservation
    template_name = "reservations/reservation_list.html"
    context_object_name = "reservations"

    def get_queryset(self):

        profile = getattr(self.request.user, "profile", None)

        if not profile:
            return Reservation.objects.none()

        if profile.role == "student":
            return Reservation.objects.filter(
                student=self.request.user
            )

        if profile.role == "hostel_owner":
            return Reservation.objects.filter(
                room__hostel__owner=self.request.user
            )

        return Reservation.objects.none()


class ReservationDetailView(LoginRequiredMixin, DetailView):
    model = Reservation
    template_name = "reservations/reservation_detail.html"
    context_object_name = "reservation"

    def get_queryset(self):

        profile = getattr(self.request.user, "profile", None)

        if not profile:
            return Reservation.objects.none()

        if profile.role == "student":
            return Reservation.objects.filter(
                student=self.request.user
            )

        if profile.role == "hostel_owner":
            return Reservation.objects.filter(
                room__hostel__owner=self.request.user
            )

        return Reservation.objects.none()


class ReservationCreateView(
    LoginRequiredMixin,
    StudentRequiredMixin,
    CreateView,
):
    model = Reservation
    form_class = ReservationForm
    template_name = "reservations/reservation_form.html"
    success_url = reverse_lazy("reservation_list")

    def get_initial(self):
        initial = super().get_initial()

        room_id = self.request.GET.get("room")

        if room_id:
            initial["room"] = room_id

        return initial

    def form_valid(self, form):

        room = form.cleaned_data["room"]

        # Prevent multiple active reservations for the same room
        room_already_reserved = Reservation.objects.filter(
            room=room,
            status__in=[
                Reservation.Status.PENDING,
                Reservation.Status.APPROVED,
            ]
        ).exists()

        if room_already_reserved:

            messages.warning(
                self.request,
                "This room already has an active reservation."
            )

            return redirect("reservation_list")

        form.instance.student = self.request.user

        return super().form_valid(form)


class ReservationUpdateView(
    LoginRequiredMixin,
    OwnerRequiredMixin,
    UpdateView,
):
    model = Reservation
    form_class = ReservationStatusForm
    template_name = "reservations/reservation_form.html"
    success_url = reverse_lazy("reservation_list")

    def test_func(self):
        reservation = self.get_object()

        return (
            reservation.room.hostel.owner
            == self.request.user
        )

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


class OwnerReservationListView(
    LoginRequiredMixin,
    OwnerRequiredMixin,
    ListView,
):
    model = Reservation
    template_name = "reservations/owner_reservation_list.html"
    context_object_name = "reservations"

    def get_queryset(self):
        return (
            Reservation.objects.filter(
                room__hostel__owner=self.request.user
            )
            .select_related(
                "student",
                "room",
                "room__hostel"
            )
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        reservations = context["reservations"]

        context["pending_reservations"] = [
            reservation
            for reservation in reservations
            if reservation.status == Reservation.Status.PENDING
        ]

        context["approved_reservations"] = [
            reservation
            for reservation in reservations
            if reservation.status == Reservation.Status.APPROVED
        ]

        context["rejected_reservations"] = [
            reservation
            for reservation in reservations
            if reservation.status == Reservation.Status.REJECTED
        ]

        return context


def _owner_reservation(request, pk):

    profile = getattr(
        request.user,
        "profile",
        None,
    )

    if (
        profile is None
        or profile.role != Profile.Role.HOSTEL_OWNER
    ):
        return None

    return get_object_or_404(
        Reservation.objects.select_related(
            "room",
            "room__hostel",
        ),
        pk=pk,
        room__hostel__owner=request.user,
    )


@login_required
@require_POST
def approve_reservation(request, pk):

    reservation = _owner_reservation(
        request,
        pk,
    )

    if reservation is None:
        messages.warning(
            request,
            "Only hostel owners can manage reservations."
        )
        return redirect("dashboard")

    if reservation.status != Reservation.Status.PENDING:
        messages.warning(
            request,
            "Only pending reservations can be approved."
        )
        return redirect("owner_reservation_list")

    with transaction.atomic():

        reservation.status = Reservation.Status.APPROVED
        reservation.save(
            update_fields=["status"]
        )

        room = reservation.room
        room.status = Room.Status.RESERVED
        room.save(
            update_fields=["status"]
        )

    messages.success(
        request,
        f"Approved {reservation.student.username}'s request for room {reservation.room.room_number}.",
    )

    return redirect("owner_reservation_list")


@login_required
@require_POST
def reject_reservation(request, pk):

    reservation = _owner_reservation(
        request,
        pk,
    )

    if reservation is None:
        messages.warning(
            request,
            "Only hostel owners can manage reservations."
        )
        return redirect("dashboard")

    if reservation.status != Reservation.Status.PENDING:
        messages.warning(
            request,
            "Only pending reservations can be rejected."
        )
        return redirect("owner_reservation_list")

    with transaction.atomic():

        reservation.status = Reservation.Status.REJECTED
        reservation.save(
            update_fields=["status"]
        )

        room = reservation.room
        room.status = Room.Status.AVAILABLE
        room.save(
            update_fields=["status"]
        )

    messages.success(
        request,
        f"Rejected {reservation.student.username}'s request for room {reservation.room.room_number}.",
    )

    return redirect("owner_reservation_list")