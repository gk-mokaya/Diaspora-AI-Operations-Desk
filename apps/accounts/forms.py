from django import forms
from django.contrib.auth import authenticate
from django.contrib.auth.forms import PasswordChangeForm

from apps.accounts.models import AccountInvitation, User


class RegistrationForm(forms.ModelForm):
    password1 = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={"placeholder": "Create a password"}),
    )
    password2 = forms.CharField(
        label="Confirm password",
        widget=forms.PasswordInput(attrs={"placeholder": "Repeat your password"}),
    )

    class Meta:
        model = User
        fields = ("first_name", "last_name", "email", "phone_number", "company_name")
        widgets = {
            "first_name": forms.TextInput(attrs={"placeholder": "Kevin"}),
            "last_name": forms.TextInput(attrs={"placeholder": "Mwaura"}),
            "email": forms.EmailInput(attrs={"placeholder": "kevin@example.com"}),
            "phone_number": forms.TextInput(attrs={"placeholder": "+254700000000"}),
            "company_name": forms.TextInput(attrs={"placeholder": "Company name"}),
        }

    def clean_password2(self):
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Passwords do not match.")
        return password2

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = User.RoleChoices.CUSTOMER
        user.set_password(self.cleaned_data["password1"])
        if commit:
            user.save()
        return user


class LoginForm(forms.Form):
    email = forms.EmailField(widget=forms.EmailInput(attrs={"placeholder": "you@example.com"}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={"placeholder": "Your password"}))

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get("email")
        password = cleaned_data.get("password")
        if email and password:
            user = authenticate(email=email, password=password)
            if user is None:
                raise forms.ValidationError("Invalid email or password.")
            cleaned_data["user"] = user
        return cleaned_data


class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ("first_name", "last_name", "email", "phone_number", "company_name")
        widgets = {
            "first_name": forms.TextInput(attrs={"placeholder": "Kevin"}),
            "last_name": forms.TextInput(attrs={"placeholder": "Mwaura"}),
            "email": forms.EmailInput(attrs={"placeholder": "kevin@example.com"}),
            "phone_number": forms.TextInput(attrs={"placeholder": "+254700000000"}),
            "company_name": forms.TextInput(attrs={"placeholder": "Company name"}),
        }


class CustomPasswordChangeForm(PasswordChangeForm):
    pass


class InvitationCreateForm(forms.ModelForm):
    class Meta:
        model = AccountInvitation
        fields = ("email", "role")
        widgets = {
            "email": forms.EmailInput(attrs={"placeholder": "operator@example.com"}),
        }


class InvitationAcceptForm(forms.Form):
    first_name = forms.CharField(widget=forms.TextInput(attrs={"placeholder": "Kevin"}))
    last_name = forms.CharField(widget=forms.TextInput(attrs={"placeholder": "Mwaura"}))
    phone_number = forms.CharField(required=False, widget=forms.TextInput(attrs={"placeholder": "+254700000000"}))
    company_name = forms.CharField(required=False, widget=forms.TextInput(attrs={"placeholder": "Company name"}))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={"placeholder": "Create a password"}))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={"placeholder": "Repeat your password"}))

    def clean_password2(self):
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Passwords do not match.")
        return password2
