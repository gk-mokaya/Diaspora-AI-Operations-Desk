import uuid

from django.db import models


class Task(models.Model):
    class IntentChoices(models.TextChoices):
        SEND_MONEY = "send_money", "Send money"
        GET_AIRPORT_TRANSFER = "get_airport_transfer", "Airport transfer"
        HIRE_SERVICE = "hire_service", "Hire service"
        VERIFY_DOCUMENT = "verify_document", "Verify document"
        CHECK_STATUS = "check_status", "Check status"

    class StatusChoices(models.TextChoices):
        PENDING = "Pending", "Pending"
        IN_PROGRESS = "In Progress", "In Progress"
        COMPLETED = "Completed", "Completed"

    class RiskLevelChoices(models.TextChoices):
        LOW = "LOW", "Low"
        MEDIUM = "MEDIUM", "Medium"
        HIGH = "HIGH", "High"

    class TrustLevelChoices(models.TextChoices):
        NEW = "NEW", "New"
        TRUSTED = "TRUSTED", "Trusted"
        HIGH_RISK = "HIGH_RISK", "High risk"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_by = models.ForeignKey(
        "accounts.User",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="tasks",
    )
    task_code = models.CharField(max_length=20, unique=True)
    raw_request = models.TextField()
    intent = models.CharField(max_length=50, choices=IntentChoices.choices)
    risk_score = models.PositiveSmallIntegerField(default=0)
    risk_level = models.CharField(max_length=10, choices=RiskLevelChoices.choices, default=RiskLevelChoices.LOW)
    ai_confidence = models.FloatField(default=0)
    customer_trust_level = models.CharField(
        max_length=20, choices=TrustLevelChoices.choices, default=TrustLevelChoices.NEW
    )
    assigned_team = models.CharField(max_length=100, blank=True)
    status = models.CharField(max_length=20, choices=StatusChoices.choices, default=StatusChoices.PENDING)
    flagged_reason = models.TextField(blank=True)
    ai_payload = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.task_code} - {self.intent}"


class TaskEntity(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="entities")
    entity_key = models.CharField(max_length=50)
    entity_value = models.TextField()


class TaskStep(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="steps")
    step_order = models.PositiveSmallIntegerField()
    step_description = models.TextField()
    completed = models.BooleanField(default=False)

    class Meta:
        ordering = ["step_order"]


class TaskMessage(models.Model):
    class MessageTypeChoices(models.TextChoices):
        WHATSAPP = "whatsapp", "WhatsApp"
        EMAIL = "email", "Email"
        SMS = "sms", "SMS"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="messages")
    message_type = models.CharField(max_length=20, choices=MessageTypeChoices.choices)
    message_content = models.TextField()


class TaskStatusHistory(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="status_history")
    old_status = models.CharField(max_length=20, blank=True, default="")
    new_status = models.CharField(max_length=20)
    note = models.TextField(blank=True)
    changed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-changed_at"]


class TaskRiskFactor(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="risk_factors")
    factor_name = models.CharField(max_length=100)
    factor_score = models.IntegerField()
    explanation = models.TextField()


class TaskTimeline(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="timeline_events")
    event = models.TextField()
    detail = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["timestamp"]
