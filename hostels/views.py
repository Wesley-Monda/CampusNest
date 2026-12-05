from django.shortcuts import render
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Hostel, Room
from .forms import HostelForm, RoomForm
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)


class HostelListView(ListView):
    model = Hostel
    template_name = "hostels/hostel_list.html"
    context_object_name = "hostels"


class HostelDetailView(DetailView):
    model = Hostel
    template_name = "hostels/hostel_detail.html"
    context_object_name = "hostel"


class HostelCreateView(LoginRequiredMixin, CreateView):
    model = Hostel
    form_class = HostelForm
    template_name = "hostels/hostel_form.html"
    success_url = reverse_lazy("hostel_list")

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class HostelUpdateView(LoginRequiredMixin, UpdateView):
    model = Hostel
    form_class = HostelForm
    template_name = "hostels/hostel_form.html"
    success_url = reverse_lazy("hostel_list")


class HostelDeleteView(LoginRequiredMixin, DeleteView):
    model = Hostel
    template_name = "hostels/hostel_confirm_delete.html"
    success_url = reverse_lazy("hostel_list")

class RoomListView(ListView):
    model = Room
    template_name = "hostels/room_list.html"
    context_object_name = "rooms"


class RoomDetailView(DetailView):
    model = Room
    template_name = "hostels/room_detail.html"
    context_object_name = "room"


class RoomCreateView(LoginRequiredMixin, CreateView):
    model = Room
    form_class = RoomForm
    template_name = "hostels/room_form.html"

    def get_success_url(self):
        return reverse_lazy("room_list")


class RoomUpdateView(LoginRequiredMixin, UpdateView):
    model = Room
    form_class = RoomForm
    template_name = "hostels/room_form.html"

    def get_success_url(self):
        return reverse_lazy("room_list")


class RoomDeleteView(LoginRequiredMixin, DeleteView):
    model = Room
    template_name = "hostels/room_confirm_delete.html"
    success_url = reverse_lazy("room_list")