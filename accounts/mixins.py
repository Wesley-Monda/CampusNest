from django.contrib.auth.mixins import UserPassesTestMixin


class OwnerRequiredMixin(UserPassesTestMixin):
    raise_exception = False

    def test_func(self):
        profile = getattr(
            self.request.user,
            "profile",
            None,
        )

        return (
            profile is not None
            and profile.role == "hostel_owner"
        )


class StudentRequiredMixin(UserPassesTestMixin):
    raise_exception = False

    def test_func(self):
        profile = getattr(
            self.request.user,
            "profile",
            None,
        )

        return (
            profile is not None
            and profile.role == "student"
        )