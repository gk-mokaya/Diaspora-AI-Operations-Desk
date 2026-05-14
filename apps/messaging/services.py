from django.utils.text import Truncator


def generate_messages(task) -> dict[str, str]:
    code = task.task_code
    intent = task.intent.replace("_", " ").title()
    detail_summary = Truncator(task.raw_request).chars(160)

    whatsapp = (
        f"Hi! Your request has been received.\n"
        f"Task Code: {code}\n"
        f"Intent: {intent}\n"
        f"We’re processing it now."
    )

    email = (
        f"Subject: Request received - {code}\n\n"
        f"Hello,\n\n"
        f"We have received your request and created task {code}.\n"
        f"Intent: {intent}\n"
        f"Request summary: {detail_summary}\n\n"
        f"Our team will review the task and update you shortly.\n"
    )

    sms = f"{code}: {intent} received. We are processing your request."

    return {"whatsapp": whatsapp, "email": email, "sms": sms[:160]}
