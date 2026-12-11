from django.urls import reverse
from django.shortcuts import get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView

from hostels.models import Hostel
from .models import Review
from .forms import ReviewForm


class ReviewCreateView(
    LoginRequiredMixin,
    CreateView,
):
    model = Review
    form_class = ReviewForm
    template_name = "reviews/review_form.html"

    def dispatch(self, request, *args, **kwargs):
        self.hostel = get_object_or_404(
            Hostel,
            pk=kwargs["hostel_id"]
        )
        return super().dispatch(
            request,
            *args,
            **kwargs
        )

    def form_valid(self, form):
        form.instance.student = self.request.user
        form.instance.hostel = self.hostel

        return super().form_valid(form)

    def get_success_url(self):
        return reverse(
            "hostel_detail",
            kwargs={"pk": self.hostel.pk}
        )