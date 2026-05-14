from __future__ import annotations

from django.db import transaction
from django.utils import timezone

from apps.ai_engine.services import extract_request_data
from apps.assignments.services import assign_team
from apps.messaging.services import generate_messages
from apps.risk_engine.services import score_request
from apps.tasks.models import Task, TaskEntity, TaskMessage, TaskRiskFactor, TaskStatusHistory, TaskStep, TaskTimeline
from apps.workflows.services import build_workflow


def _generate_task_code() -> str:
    year = timezone.now().year
    count = Task.objects.filter(created_at__year=year).count() + 1
    return f"VUN-{year}-{count:04d}"


@transaction.atomic
def create_task_from_request(raw_request: str, returning_customer: bool = False, created_by=None) -> Task:
    extraction = extract_request_data(raw_request)
    risk = score_request(extraction.intent, extraction.entities, returning_customer=returning_customer)
    assigned_team = assign_team(extraction.intent, risk.risk_score)
    workflow_steps = extraction.workflow_steps or build_workflow(extraction.intent, extraction.entities)

    task = Task.objects.create(
        created_by=created_by,
        task_code=_generate_task_code(),
        raw_request=raw_request,
        intent=extraction.intent,
        risk_score=risk.risk_score,
        risk_level=risk.risk_level,
        ai_confidence=extraction.confidence,
        customer_trust_level=risk.trust_level,
        assigned_team=assigned_team,
        status=Task.StatusChoices.PENDING,
        flagged_reason="; ".join(risk.reasons),
        ai_payload={
            "intent": extraction.intent,
            "confidence": extraction.confidence,
            "entities": extraction.entities,
            "workflow_steps": workflow_steps,
        },
    )

    for key, value in extraction.entities.items():
        TaskEntity.objects.create(task=task, entity_key=key, entity_value=str(value))

    for index, description in enumerate(workflow_steps, start=1):
        TaskStep.objects.create(task=task, step_order=index, step_description=description)

    messages = generate_messages(task)
    for message_type, content in messages.items():
        TaskMessage.objects.create(task=task, message_type=message_type, message_content=content)

    for factor in risk.factors or [{"factor_name": reason, "factor_score": 0, "explanation": reason} for reason in risk.reasons]:
        TaskRiskFactor.objects.create(
            task=task,
            factor_name=factor["factor_name"],
            factor_score=factor["factor_score"],
            explanation=factor["explanation"],
        )

    TaskStatusHistory.objects.create(task=task, old_status="", new_status=task.status, note="Task created")
    TaskTimeline.objects.create(
        task=task,
        event="Task created and queued for review",
        detail=f"Assigned to {assigned_team}",
    )
    return task
