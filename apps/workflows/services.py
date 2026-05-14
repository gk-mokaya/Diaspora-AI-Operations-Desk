def build_workflow(intent: str, entities: dict) -> list[str]:
    if intent == "send_money":
        amount = entities.get("amount", "the requested amount")
        destination = entities.get("location", "the recipient location")
        return [
            "Verify sender identity",
            f"Confirm transfer details for {amount} KES to {destination}",
            "Initiate remittance workflow",
            "Record confirmation for audit trail",
        ]
    if intent == "verify_document":
        doc_type = entities.get("document_type", "document")
        return [
            f"Review submitted {doc_type} details",
            "Check for inconsistencies or missing fields",
            "Escalate to legal review if required",
            "Update verification outcome",
        ]
    if intent == "get_airport_transfer":
        location = entities.get("location", "airport")
        return [
            f"Confirm pickup for the {location} transfer",
            "Match a driver with the route",
            "Schedule transfer and notify customer",
            "Track completion and close task",
        ]
    return [
        "Confirm request details",
        "Match the appropriate local team",
        "Track delivery of the task",
        "Notify the customer on completion",
    ]
