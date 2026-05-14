import json

from django.test import Client, TestCase

from apps.accounts.models import User
from apps.tasks.models import Task
from apps.tasks.services import create_task_from_request


class TaskPipelineTests(TestCase):
    def test_create_task_builds_related_records(self):
        task = create_task_from_request("Please send KES 20000 to my mother in Eldoret urgently.")

        self.assertEqual(task.intent, "send_money")
        self.assertEqual(task.assigned_team, "Finance Team")
        self.assertGreater(task.risk_score, 0)
        self.assertEqual(task.entities.count(), 4)
        self.assertGreaterEqual(task.steps.count(), 4)
        self.assertEqual(task.messages.count(), 3)
        self.assertEqual(task.status_history.count(), 1)


class TaskApiTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            email="ops@vunoh.com",
            password="Demo@1234",
            first_name="Ops",
            last_name="User",
            is_staff=True,
        )
        self.client.force_login(self.user)

    def test_create_api_returns_task(self):
        response = self.client.post(
            "/api/tasks/create/",
            data=json.dumps({"raw_request": "Please verify my land title deed for the plot in Karen."}),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 201)
        payload = response.json()["task"]
        self.assertEqual(payload["intent"], "verify_document")
        self.assertEqual(payload["assigned_team"], "Legal Team")
        self.assertEqual(payload["created_by"], "Ops User")

    def test_dashboard_and_detail_pages_render(self):
        task = create_task_from_request("Can someone clean my apartment in Westlands on Friday?")
        dashboard_response = self.client.get("/")
        detail_response = self.client.get(f"/tasks/{task.id}/")

        self.assertEqual(dashboard_response.status_code, 200)
        self.assertEqual(detail_response.status_code, 200)

    def test_customer_can_only_see_own_tasks(self):
        customer = User.objects.create_user(
            email="customer@example.com",
            password="Demo@1234",
            first_name="Customer",
            last_name="User",
        )
        self.client.logout()
        self.client.force_login(customer)
        create_task_from_request("Please send KES 1000 to my mother in Kisumu.", created_by=customer)

        response = self.client.get("/api/tasks/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()["tasks"]), 1)
