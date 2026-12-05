from django.urls import path

from .views import (
    HostelListView,
    HostelDetailView,
    HostelCreateView,
    HostelUpdateView,
    HostelDeleteView,
    RoomListView,
    RoomDetailView,
    RoomCreateView,
    RoomUpdateView,
    RoomDeleteView,
)

urlpatterns = [
    path("", HostelListView.as_view(), name="hostel_list"),
    path("create/", HostelCreateView.as_view(), name="hostel_create"),
    path("<int:pk>/", HostelDetailView.as_view(), name="hostel_detail"),
    path("<int:pk>/update/", HostelUpdateView.as_view(), name="hostel_update"),
    path("<int:pk>/delete/", HostelDeleteView.as_view(), name="hostel_delete"),
    path("rooms/", RoomListView.as_view(), name="room_list"),
    path("rooms/create/", RoomCreateView.as_view(), name="room_create"),
    path("rooms/<int:pk>/", RoomDetailView.as_view(), name="room_detail"),
    path("rooms/<int:pk>/update/", RoomUpdateView.as_view(), name="room_update"),
    path("rooms/<int:pk>/delete/", RoomDeleteView.as_view(), name="room_delete"),
]