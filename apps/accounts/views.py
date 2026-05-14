from django.contrib import messages
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme
from django.utils import timezone
from datetime import timedelta
from django.views.decorators.http import require_http_methods, require_POST

from apps.accounts.forms import (
    CustomPasswordChangeForm,
    InvitationAcceptForm,
    InvitationCreateForm,
    LoginForm,
    ProfileForm,
    RegistrationForm,
)
from apps.accounts.models import AccountInvitation, User
from apps.accounts.utils import is_admin_user


@require_http_methods(["GET", "POST"])
def register_view(request):
    if request.user.is_authenticated:
        return redirect("home")

    form = RegistrationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Account created successfully.")
        return redirect("home")
    return render(request, "accounts/register.html", {"form": form})


@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.user.is_authenticated:
        return redirect("home")

    form = LoginForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.cleaned_data["user"])
        messages.success(request, "Welcome back.")
        next_url = request.GET.get("next") or reverse("home")
        if not url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()):
            next_url = reverse("home")
        return redirect(next_url)
    return render(request, "accounts/login.html", {"form": form})


@require_POST
def logout_view(request):
    logout(request)
    messages.info(request, "You have been signed out.")
    return redirect("accounts:login")


@login_required
@require_http_methods(["GET", "POST"])
def profile_view(request):
    form = ProfileForm(request.POST or None, instance=request.user)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Profile updated.")
        return redirect("accounts:profile")
    return render(request, "accounts/profile.html", {"form": form})


@login_required
@require_http_methods(["GET", "POST"])
def password_change_view(request):
    form = CustomPasswordChangeForm(user=request.user, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        update_session_auth_hash(request, user)
        messages.success(request, "Password updated.")
        return redirect("accounts:profile")
    return render(request, "accounts/password_change.html", {"form": form})


@login_required
@require_http_methods(["GET", "POST"])
def invitations_view(request):
    if not is_admin_user(request.user):
        return redirect("home")

    form = InvitationCreateForm(request.POST or None)
    invitations = AccountInvitation.objects.select_related("invited_by").all()

    if request.method == "POST" and form.is_valid():
        invitation = form.save(commit=False)
        invitation.invited_by = request.user
        invitation.expires_at = timezone.now() + timedelta(days=7)
        invitation.save()

        invite_link = request.build_absolute_uri(f"/auth/invite/{invitation.token}/")
        send_mail(
            subject="Vunoh invitation to join the operations desk",
            message=(
                f"Hello,\n\nYou have been invited to join Vunoh Diaspora AI Operations Desk as a "
                f"{invitation.get_role_display()}.\n\nAccept your invitation here:\n{invite_link}\n\n"
                "This link expires in 7 days."
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[invitation.email],
            fail_silently=True,
        )
        messages.success(request, f"Invitation sent to {invitation.email}.")
        return redirect("accounts:invitations")

    return render(
        request,
        "accounts/invitations.html",
        {"form": form, "invitations": invitations, "is_admin_user": True},
    )


@require_http_methods(["GET", "POST"])
def invitation_accept_view(request, token):
    invitation = get_object_or_404(AccountInvitation, token=token)
    invitation.mark_expired_if_needed()
    if invitation.status != AccountInvitation.StatusChoices.PENDING:
        return render(request, "accounts/invitation_invalid.html", {"invitation": invitation}, status=400)

    if request.method == "POST":
        form = InvitationAcceptForm(request.POST)
        if form.is_valid():
            user = User.objects.filter(email=invitation.email).first()
            if user is None:
                user = User(email=invitation.email)
            user.first_name = form.cleaned_data["first_name"]
            user.last_name = form.cleaned_data["last_name"]
            user.phone_number = form.cleaned_data["phone_number"]
            user.company_name = form.cleaned_data["company_name"]
            user.role = invitation.role
            user.is_staff = invitation.role == User.RoleChoices.MANAGER
            user.is_superuser = False
            user.is_active = True
            user.set_password(form.cleaned_data["password1"])
            user.save()

            invitation.status = AccountInvitation.StatusChoices.ACCEPTED
            invitation.accepted_at = timezone.now()
            invitation.save(update_fields=["status", "accepted_at"])

            login(request, user)
            messages.success(request, "Invitation accepted successfully.")
            return redirect("home")
    else:
        form = InvitationAcceptForm(initial={"email": invitation.email})

    return render(
        request,
        "accounts/invitation_accept.html",
        {"form": form, "invitation": invitation},
    )
