import re
from dataclasses import dataclass
from typing import Any

from apps.ai_engine.providers import get_llm_extraction


SUPPORTED_INTENTS = {
    "send money": "send_money",
    "remit": "send_money",
    "remittance": "send_money",
    "transfer money": "send_money",
    "send money": "send_money",
    "airport transfer": "get_airport_transfer",
    "airport_transfer": "get_airport_transfer",
    "transfer to airport": "get_airport_transfer",
    "clean": "hire_service",
    "lawyer": "hire_service",
    "errand": "hire_service",
    "hire": "hire_service",
    "verify": "verify_document",
    "land title": "verify_document",
    "certificate": "verify_document",
    "id": "verify_document",
    "check status": "check_status",
    "status": "check_status",
}


SUPPORTED_INTENT_VALUES = {
    "send_money",
    "get_airport_transfer",
    "hire_service",
    "verify_document",
    "check_status",
}


@dataclass
class AIExtractionResult:
    intent: str
    confidence: float
    entities: dict[str, Any]
    workflow_steps: list[str]


def _guess_intent(raw_request: str) -> str:
    text = raw_request.lower()
    if any(keyword in text for keyword in ["airport transfer", "airport_transfer", "to the airport", "from the airport"]):
        return "get_airport_transfer"
    if any(keyword in text for keyword in ["land title", "title deed", "certificate", "national id", "id card"]):
        return "verify_document"
    if "check status" in text or ("status" in text and "task" in text):
        return "check_status"
    if any(keyword in text for keyword in ["send money", "send kes", "send ksh", "remit", "transfer money", "transfer kes", "transfer ksh", "money to", "send to my", "send to the"]):
        return "send_money"
    for keyword, intent in SUPPORTED_INTENTS.items():
        if keyword in text:
            return intent
    return "hire_service"


def _extract_amount(text: str) -> str | None:
    match = re.search(r"(?:kes|ksh|usd|eur|gbp)?\s*([0-9][0-9,]*)", text, re.I)
    if match:
        return match.group(1).replace(",", "")
    return None


def _extract_location(text: str) -> str | None:
    markers = ["eldoret", "kisumu", "karen", "westlands", "nakuru", "mombasa", "nairobi", "airport", "thika", "nyeri"]
    lowered = text.lower()
    for marker in markers:
        if marker in lowered:
            return marker.title()
    return None


def _extract_recipient(text: str) -> str | None:
    lowered = text.lower()
    for keyword in ["mother", "mum", "father", "dad", "sister", "brother", "wife", "husband"]:
        if keyword in lowered:
            return keyword
    return None


def _infer_entities(raw_request: str, intent: str) -> dict[str, Any]:
    lowered = raw_request.lower()
    entities: dict[str, Any] = {}

    amount = _extract_amount(raw_request)
    if amount:
        entities["amount"] = amount

    location = _extract_location(raw_request)
    if location:
        entities["location"] = location

    recipient = _extract_recipient(raw_request)
    if recipient:
        entities["recipient"] = recipient

    if "urgent" in lowered or "asap" in lowered or "immediately" in lowered:
        entities["urgency"] = "high"
    elif "today" in lowered or "tomorrow" in lowered:
        entities["urgency"] = "medium"

    if intent == "verify_document":
        if "title" in lowered:
            entities["document_type"] = "land_title"
        elif "id" in lowered:
            entities["document_type"] = "national_id"
        elif "certificate" in lowered:
            entities["document_type"] = "certificate"
    elif intent == "hire_service":
        for service in ["cleaning", "lawyer", "errand", "moving", "plumbing", "delivery"]:
            if service in lowered:
                entities["service_type"] = service
                break
    elif intent == "get_airport_transfer":
        entities["service_type"] = "airport_transfer"

    return entities


def _build_steps(intent: str, entities: dict[str, Any]) -> list[str]:
    if intent == "send_money":
        return [
            "Verify sender identity",
            "Confirm recipient details",
            "Review amount and destination",
            "Initiate transfer",
            "Send customer confirmation",
        ]
    if intent == "verify_document":
        return [
            "Check document type and image quality",
            "Validate key details against trusted sources",
            "Escalate to legal review if needed",
            "Record verification outcome",
            "Notify customer with summary",
        ]
    if intent == "get_airport_transfer":
        return [
            "Confirm pickup and drop-off details",
            "Match a suitable driver",
            "Schedule transfer window",
            "Track fulfillment",
            "Send completion confirmation",
        ]
    if intent == "check_status":
        return [
            "Fetch task record",
            "Review current progress",
            "Display latest updates to customer",
        ]
    return [
        "Confirm service category",
        "Match local provider",
        "Schedule task",
        "Track completion",
        "Send final confirmation",
    ]


def _normalize_intent(value: str, raw_request: str) -> str:
    intent = str(value or "").strip().lower()
    if intent in SUPPORTED_INTENT_VALUES:
        return intent
    return _guess_intent(raw_request)


def _normalize_confidence(value: float | int | None) -> float:
    try:
        confidence = float(value)
    except (TypeError, ValueError):
        return 0.0
    return max(0.0, min(100.0, confidence))


def extract_request_data(raw_request: str) -> AIExtractionResult:
    llm_result = get_llm_extraction(raw_request)
    if llm_result:
        intent = _normalize_intent(llm_result.intent, raw_request)
        entities = llm_result.entities or _infer_entities(raw_request, intent)
        workflow_steps = llm_result.workflow_steps or _build_steps(intent, entities)
        confidence = _normalize_confidence(llm_result.confidence or 85.0)
        if not confidence:
            confidence = 85.0
        return AIExtractionResult(intent=intent, confidence=confidence, entities=entities, workflow_steps=workflow_steps)

    intent = _guess_intent(raw_request)
    entities = _infer_entities(raw_request, intent)
    workflow_steps = _build_steps(intent, entities)
    confidence = 92.0 if entities else 78.0
    return AIExtractionResult(intent=intent, confidence=confidence, entities=entities, workflow_steps=workflow_steps)
