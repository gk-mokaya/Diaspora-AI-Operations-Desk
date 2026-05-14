from django.core.management.base import BaseCommand

from apps.accounts.models import User


class Command(BaseCommand):
    help = "Seed demo auth users for local testing."

    def handle(self, *args, **options):
        demo_users = [
            {
                "email": "customer@vunoh.com",
                "password": "Customer@1234",
                "first_name": "Demo",
                "last_name": "Customer",
                "phone_number": "+254733333333",
                "company_name": "Vunoh Demo",
                "role": User.RoleChoices.CUSTOMER,
                "is_staff": False,
                "is_superuser": False,
            },
            {
                "email": "demo@vunoh.com",
                "password": "Demo@1234",
                "first_name": "Demo",
                "last_name": "Admin",
                "phone_number": "+254700000000",
                "company_name": "Vunoh Demo",
                "role": User.RoleChoices.MANAGER,
                "is_staff": True,
                "is_superuser": True,
            },
            {
                "email": "operator@vunoh.com",
                "password": "Operator@1234",
                "first_name": "Demo",
                "last_name": "Operator",
                "phone_number": "+254711111111",
                "company_name": "Vunoh Demo",
                "role": User.RoleChoices.OPERATOR,
                "is_staff": False,
                "is_superuser": False,
            },
            {
                "email": "manager@vunoh.com",
                "password": "Manager@1234",
                "first_name": "Demo",
                "last_name": "Manager",
                "phone_number": "+254722222222",
                "company_name": "Vunoh Demo",
                "role": User.RoleChoices.MANAGER,
                "is_staff": True,
                "is_superuser": False,
            },
        ]

        for payload in demo_users:
            user, created = User.objects.get_or_create(
                email=payload["email"],
                defaults={
                    "first_name": payload["first_name"],
                    "last_name": payload["last_name"],
                    "phone_number": payload["phone_number"],
                    "company_name": payload["company_name"],
                    "role": payload["role"],
                    "is_staff": payload["is_staff"],
                    "is_superuser": payload["is_superuser"],
                    "is_active": True,
                },
            )
            if created:
                user.set_password(payload["password"])
                user.save(update_fields=["password"])
                self.stdout.write(self.style.SUCCESS(f"Created demo user {payload['email']} / {payload['password']}"))
            else:
                user.role = payload["role"]
                user.is_staff = payload["is_staff"]
                user.is_superuser = payload["is_superuser"]
                user.is_active = True
                user.save(update_fields=["role", "is_staff", "is_superuser", "is_active"])
                self.stdout.write(self.style.WARNING(f"Demo user already exists: {payload['email']}"))
