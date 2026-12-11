from django.urls import path
from .views import ReviewCreateView

urlpatterns = [
    path(
        "hostel/<int:hostel_id>/add/",
        ReviewCreateView.as_view(),
        name="add_review",
    ),
]