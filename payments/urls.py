from django.urls import path
from . import views

urlpatterns = [
    path("pay/<int:reservation_id>/", views.initiate_payment, name="initiate_payment"),
    path("status/<int:reservation_id>/", views.payment_status, name="payment_status"),
    path("callback/", views.mpesa_callback, name="mpesa_callback"),
]