from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_http_methods, require_POST

from hostels.models import Hostel, Room
from reservations.models import Reservation

from .forms import LoginForm, RegisterForm
from .models import Profile


def _safe_next_url(request):
    next_url = request.POST.get("next") or request.GET.get("next")

    if next_url and url_has_allowed_host_and_scheme(
        next_url,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return next_url

    return None


def home(request):

    # Logged-in users should go directly to dashboard
    if request.user.is_authenticated:
        return redirect("dashboard")

    context = {
        "total_hostels": Hostel.objects.count(),
        "total_rooms": Room.objects.count(),
        "total_reservations": Reservation.objects.count(),
        "featured_hostels": Hostel.objects.all()[:3],
    }

    return render(
        request,
        "accounts/home.html",
        context,
    )


@require_http_methods(["GET", "POST"])
def register(request):

    if request.user.is_authenticated:
        return redirect("dashboard")

    form = RegisterForm(request.POST or None)

    if request.method == "POST" and form.is_valid():

        user = form.save()

        login(request, user)

        messages.success(
            request,
            "Your CampusNest account is ready."
        )

        return redirect("dashboard")

    return render(
        request,
        "accounts/register.html",
        {
            "form": form,
        },
    )


@require_http_methods(["GET", "POST"])
def login_view(request):

    if request.user.is_authenticated:
        return redirect("dashboard")

    form = LoginForm(
        request,
        data=request.POST or None,
    )

    if request.method == "POST" and form.is_valid():

        login(
            request,
            form.get_user(),
        )

        messages.success(
            request,
            "You are now signed in."
        )

        return redirect(
            _safe_next_url(request)
            or "dashboard"
        )

    return render(
        request,
        "accounts/login.html",
        {
            "form": form,
            "next": request.GET.get(
                "next",
                "",
            ),
        },
    )


@require_POST
def logout_view(request):

    logout(request)

    messages.info(
        request,
        "You have been logged out."
    )

    return redirect("login")


@login_required
def dashboard(request):

    profile = request.user.profile

    context = {
        "profile": profile,
    }

    if profile.role == "student":

        reservations = (
            Reservation.objects.filter(student=request.user)
            .select_related("room", "room__hostel")
            .order_by("-id")
        )

        latest_reservation = reservations.first()

        context.update({
            "total_reservations": reservations.count(),
            "pending_reservations": reservations.filter(status="pending").count(),
            "approved_reservations": reservations.filter(status="approved").count(),
            "rejected_reservations": reservations.filter(status="rejected").count(),
            "latest_reservation": latest_reservation,
            "recent_reservations": reservations[:3],
        })

    elif profile.role == "hostel_owner":

        hostels = Hostel.objects.filter(owner=request.user)

        rooms = Room.objects.filter(hostel__owner=request.user)

        reservations = Reservation.objects.filter(room__hostel__owner=request.user)

        total_rooms = rooms.count()

        available_rooms = rooms.filter(status="available").count()

        reserved_rooms = rooms.filter(status="reserved").count()

        pending_reservations = reservations.filter(status="pending").count()

        approved_reservations = reservations.filter(status="approved").count()

        rejected_reservations = reservations.filter(status="rejected").count()

        occupancy_rate = 0

        if total_rooms > 0:

            occupancy_rate = round(
                (reserved_rooms / total_rooms) * 100,
                1,
            )

        context.update({
            "total_hostels": hostels.count(),
            "total_rooms": total_rooms,
            "available_rooms": available_rooms,
            "reserved_rooms": reserved_rooms,
            "reservation_requests": reservations.count(),
            "pending_reservations": pending_reservations,
            "approved_reservations": approved_reservations,
            "rejected_reservations": rejected_reservations,
            "occupancy_rate": occupancy_rate,
        })

    return render(
        request,
        "accounts/dashboard.html",
        context,
    )