def assign_team(intent: str, risk_score: int) -> str:
    if risk_score > 70:
        return "Senior Compliance Team"

    mapping = {
        "send_money": "Finance Team",
        "verify_document": "Legal Team",
        "hire_service": "Operations Team",
        "get_airport_transfer": "Logistics Team",
        "check_status": "Customer Support Team",
    }
    return mapping.get(intent, "Operations Team")
