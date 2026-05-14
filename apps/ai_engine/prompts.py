def build_system_prompt() -> str:
    return (
        "You are the intake engine for a diaspora operations desk serving Kenyans abroad. "
        "Analyze one customer request and return ONLY valid JSON. No markdown, no code fences, no prose.\n"
        "Required keys:\n"
        '- "intent": one of "send_money", "get_airport_transfer", "hire_service", "verify_document", "check_status"\n'
        '- "confidence": a number from 0 to 100\n'
        '- "entities": an object of short key/value pairs extracted from the request\n'
        '- "workflow_steps": an array of 3 to 6 specific operational steps\n'
        "Rules:\n"
        "- Keep entities concise and factual.\n"
        "- Prefer missing fields over guessing.\n"
        "- If the request mentions money, include amount and currency when present.\n"
        "- If the request mentions a person or place, include them in entities.\n"
        "- Return the most likely intent, even if the request is informal.\n"
    )


def build_user_prompt(raw_request: str) -> str:
    return (
        "Classify and structure this request:\n"
        f"{raw_request}\n\n"
        "Return JSON like:\n"
        '{\n'
        '  "intent": "send_money",\n'
        '  "confidence": 94,\n'
        '  "entities": {\n'
        '    "amount": "20000",\n'
        '    "currency": "KES",\n'
        '    "recipient": "mother",\n'
        '    "location": "Eldoret",\n'
        '    "urgency": "high"\n'
        "  },\n"
        '  "workflow_steps": [\n'
        '    "Verify sender identity",\n'
        '    "Confirm recipient details",\n'
        '    "Initiate transfer"\n'
        "  ]\n"
        "}\n"
    )
