from django.urls import path

from .views import (
    ReservationListView,
    ReservationDetailView,
    ReservationCreateView,
    ReservationUpdateView,
    OwnerReservationListView,
    approve_reservation,
    reject_reservation,
)

urlpatterns = [
    path(
        "",
        ReservationListView.as_view(),
        name="reservation_list",
    ),

    path(
        "create/",
        ReservationCreateView.as_view(),
        name="reservation_create",
    ),

    path(
        "owner/",
        OwnerReservationListView.as_view(),
        name="owner_reservation_list",
    ),

    path(
        "<int:pk>/",
        ReservationDetailView.as_view(),
        name="reservation_detail",
    ),

    path(
        "<int:pk>/update/",
        ReservationUpdateView.as_view(),
        name="reservation_update",
    ),

    path(
        "<int:pk>/approve/",
        approve_reservation,
        name="reservation_approve",
    ),

    path(
        "<int:pk>/reject/",
        reject_reservation,
        name="reservation_reject",
    ),
]