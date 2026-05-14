from django.core import mail
from django.test import Client, TestCase

from apps.accounts.models import AccountInvitation, User


class AccountFlowTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_registration_creates_customer_account(self):
        response = self.client.post(
            "/auth/register/",
            data={
                "first_name": "Kevin",
                "last_name": "Mwaura",
                "email": "kevin@example.com",
                "phone_number": "+254700000000",
                "company_name": "Vunoh Test",
                "password1": "Demo@12345",
                "password2": "Demo@12345",
            },
        )

        self.assertEqual(response.status_code, 302)
        user = User.objects.get(email="kevin@example.com")
        self.assertEqual(user.role, User.RoleChoices.CUSTOMER)
        self.assertTrue(user.check_password("Demo@12345"))

    def test_login_and_logout_flow(self):
        User.objects.create_user(
            email="demo@vunoh.com",
            password="Demo@1234",
            first_name="Demo",
            last_name="User",
        )

        login_response = self.client.post(
            "/auth/login/",
            data={"email": "demo@vunoh.com", "password": "Demo@1234"},
        )
        self.assertEqual(login_response.status_code, 302)

        dashboard_response = self.client.get("/")
        self.assertEqual(dashboard_response.status_code, 200)

        logout_response = self.client.post("/auth/logout/")
        self.assertEqual(logout_response.status_code, 302)

    def test_password_reset_sends_email(self):
        User.objects.create_user(
            email="reset@example.com",
            password="Demo@1234",
            first_name="Reset",
            last_name="User",
        )

        response = self.client.post("/auth/password-reset/", data={"email": "reset@example.com"})

        self.assertEqual(response.status_code, 302)
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn("password reset", mail.outbox[0].subject.lower())

    def test_ops_dashboard_access_is_role_based(self):
        customer = User.objects.create_user(
            email="customer@example.com",
            password="Demo@1234",
            first_name="Customer",
            last_name="User",
        )
        self.client.force_login(customer)
        self.assertEqual(self.client.get("/ops/").status_code, 403)

        self.client.logout()
        operator = User.objects.create_user(
            email="operator@example.com",
            password="Demo@1234",
            first_name="Operator",
            last_name="User",
            role=User.RoleChoices.OPERATOR,
        )
        self.client.force_login(operator)
        self.assertEqual(self.client.get("/ops/").status_code, 200)

    def test_admin_can_create_invitation_and_acceptance_creates_elevated_user(self):
        admin_user = User.objects.create_user(
            email="admin@example.com",
            password="Demo@1234",
            first_name="Admin",
            last_name="User",
            role=User.RoleChoices.ADMIN,
            is_staff=True,
            is_superuser=True,
        )
        self.client.force_login(admin_user)

        response = self.client.post(
            "/auth/invitations/",
            data={"email": "invited@example.com", "role": AccountInvitation.RoleChoices.OPERATOR},
        )
        self.assertEqual(response.status_code, 302)
        invitation = AccountInvitation.objects.get(email="invited@example.com")
        self.assertEqual(len(mail.outbox), 1)

        self.client.logout()
        accept_response = self.client.post(
            f"/auth/invite/{invitation.token}/",
            data={
                "first_name": "Invited",
                "last_name": "User",
                "phone_number": "+254700000001",
                "company_name": "Vunoh",
                "password1": "Operator@1234",
                "password2": "Operator@1234",
            },
        )

        self.assertEqual(accept_response.status_code, 302)
        user = User.objects.get(email="invited@example.com")
        self.assertEqual(user.role, User.RoleChoices.OPERATOR)
        self.assertFalse(user.is_staff)
        self.assertTrue(user.check_password("Operator@1234"))
