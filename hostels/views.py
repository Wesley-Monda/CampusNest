from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from accounts.mixins import OwnerRequiredMixin

from .forms import HostelForm, RoomForm
from .models import Hostel, Room


class HostelListView(ListView):
    model = Hostel
    template_name = "hostels/hostel_list.html"
    context_object_name = "hostels"

    def get_queryset(self):
        queryset = Hostel.objects.all()

        name = self.request.GET.get("name")
        location = self.request.GET.get("location")
        max_price = self.request.GET.get("max_price")
        available_only = self.request.GET.get("available_only")

        if name:
            queryset = queryset.filter(name__icontains=name)
        if location:
            queryset = queryset.filter(location__icontains=location)
        if max_price:
            queryset = queryset.filter(price_per_month__lte=max_price)
        if available_only:
            queryset = queryset.filter(available_rooms__gt=0)

        return queryset


class HostelDetailView(DetailView):
    model = Hostel
    template_name = "hostels/hostel_detail.html"
    context_object_name = "hostel"


class HostelCreateView(
    LoginRequiredMixin,
    OwnerRequiredMixin,
    CreateView,
):
    model = Hostel
    form_class = HostelForm
    template_name = "hostels/hostel_form.html"
    success_url = reverse_lazy("hostel_list")

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class HostelUpdateView(
    LoginRequiredMixin,
    OwnerRequiredMixin,
    UpdateView,
):
    model = Hostel
    form_class = HostelForm
    template_name = "hostels/hostel_form.html"
    success_url = reverse_lazy("hostel_list")

    def test_func(self):
        hostel = self.get_object()

        return (
            self.request.user.profile.role == "hostel_owner"
            and hostel.owner == self.request.user
        )


class HostelDeleteView(
    LoginRequiredMixin,
    OwnerRequiredMixin,
    DeleteView,
):
    model = Hostel
    template_name = "hostels/hostel_confirm_delete.html"
    success_url = reverse_lazy("hostel_list")

    def test_func(self):
        hostel = self.get_object()

        return (
            self.request.user.profile.role == "hostel_owner"
            and hostel.owner == self.request.user
        )


class RoomListView(ListView):
    model = Room
    template_name = "hostels/room_list.html"
    context_object_name = "rooms"

    def get_queryset(self):
        queryset = Room.objects.select_related("hostel").all()

        hostel = self.request.GET.get("hostel")
        room_type = self.request.GET.get("room_type")
        status = self.request.GET.get("status")

        if hostel:
            queryset = queryset.filter(hostel__name__icontains=hostel)
        if room_type:
            queryset = queryset.filter(room_type=room_type)
        if status:
            queryset = queryset.filter(status=status)

        return queryset


class RoomDetailView(DetailView):
    model = Room
    template_name = "hostels/room_detail.html"
    context_object_name = "room"


class RoomCreateView(
    LoginRequiredMixin,
    OwnerRequiredMixin,
    CreateView,
):
    model = Room
    form_class = RoomForm
    template_name = "hostels/room_form.html"

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields["hostel"].queryset = Hostel.objects.filter(owner=self.request.user)
        return form

    def get_success_url(self):
        return reverse_lazy("room_list")


class RoomUpdateView(
    LoginRequiredMixin,
    OwnerRequiredMixin,
    UpdateView,
):
    model = Room
    form_class = RoomForm
    template_name = "hostels/room_form.html"

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields["hostel"].queryset = Hostel.objects.filter(owner=self.request.user)
        return form

    def test_func(self):
        room = self.get_object()

        return (
            self.request.user.profile.role == "hostel_owner"
            and room.hostel.owner == self.request.user
        )

    def get_success_url(self):
        return reverse_lazy("room_list")


class RoomDeleteView(
    LoginRequiredMixin,
    OwnerRequiredMixin,
    DeleteView,
):
    model = Room
    template_name = "hostels/room_confirm_delete.html"
    success_url = reverse_lazy("room_list")

    def test_func(self):
        room = self.get_object()

        return (
            self.request.user.profile.role == "hostel_owner"
            and room.hostel.owner == self.request.user
        )