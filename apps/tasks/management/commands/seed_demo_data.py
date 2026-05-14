from django.core.management.base import BaseCommand

from apps.accounts.models import User
from apps.tasks.models import Task
from apps.tasks.services import create_task_from_request


class Command(BaseCommand):
    help = "Seed demo diaspora tasks for the operations desk."

    def add_arguments(self, parser):
        parser.add_argument(
            "--reset",
            action="store_true",
            help="Delete existing tasks before seeding demo data.",
        )

    def handle(self, *args, **options):
        if options["reset"]:
            Task.objects.all().delete()
            self.stdout.write(self.style.WARNING("Existing tasks cleared."))

        customer, _ = User.objects.get_or_create(
            email="customer@vunoh.com",
            defaults={
                "first_name": "Demo",
                "last_name": "Customer",
                "phone_number": "+254733333333",
                "company_name": "Vunoh Demo",
                "role": User.RoleChoices.CUSTOMER,
                "is_staff": False,
                "is_superuser": False,
            },
        )
        if not customer.has_usable_password():
            customer.set_password("Customer@1234")
            customer.save(update_fields=["password"])

        samples = [
            ("Please send KES 20,000 to my mother in Eldoret urgently.", False, customer),
            ("Please verify my land title deed for the plot in Karen.", True, customer),
            ("Can someone clean my apartment in Westlands on Friday?", False, None),
            ("I need an airport transfer from JKIA to Runda tomorrow morning.", False, None),
            ("Can you check the status of task VUN-2026-0001?", True, None),
        ]

        created = 0
        for raw_request, returning_customer, owner in samples:
            if Task.objects.filter(raw_request=raw_request).exists():
                continue
            create_task_from_request(raw_request, returning_customer=returning_customer, created_by=owner)
            created += 1

        self.stdout.write(self.style.SUCCESS(f"Seeded {created} demo tasks."))
