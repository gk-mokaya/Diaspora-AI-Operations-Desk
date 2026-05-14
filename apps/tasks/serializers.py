from apps.tasks.models import Task


def serialize_task(task: Task) -> dict:
    return {
        "id": str(task.id),
        "created_by": task.created_by.get_full_name() if task.created_by else None,
        "task_code": task.task_code,
        "raw_request": task.raw_request,
        "intent": task.intent,
        "risk_score": task.risk_score,
        "risk_level": task.risk_level,
        "ai_confidence": task.ai_confidence,
        "customer_trust_level": task.customer_trust_level,
        "assigned_team": task.assigned_team,
        "status": task.status,
        "flagged_reason": task.flagged_reason,
        "created_at": task.created_at.isoformat(),
        "updated_at": task.updated_at.isoformat(),
        "entities": [{"key": entity.entity_key, "value": entity.entity_value} for entity in task.entities.all()],
        "steps": [
            {"order": step.step_order, "description": step.step_description, "completed": step.completed}
            for step in task.steps.all()
        ],
        "messages": [{"type": message.message_type, "content": message.message_content} for message in task.messages.all()],
        "status_history": [
            {
                "old_status": history.old_status,
                "new_status": history.new_status,
                "changed_at": history.changed_at.isoformat(),
                "note": history.note,
            }
            for history in task.status_history.all()
        ],
        "risk_factors": [
            {"name": factor.factor_name, "score": factor.factor_score, "explanation": factor.explanation}
            for factor in task.risk_factors.all()
        ],
        "timeline": [
            {"event": event.event, "detail": event.detail, "timestamp": event.timestamp.isoformat()}
            for event in task.timeline_events.all()
        ],
    }
