from __future__ import annotations

from dataclasses import dataclass


@dataclass
class RiskResult:
    risk_score: int
    risk_level: str
    reasons: list[str]
    trust_level: str
    factors: list[dict]


def score_request(intent: str, entities: dict, returning_customer: bool = False) -> RiskResult:
    score = 0
    reasons: list[str] = []
    factors: list[dict] = []

    urgency = str(entities.get("urgency", "")).lower()
    amount_text = str(entities.get("amount", "")).replace(",", "")
    amount = int(amount_text) if amount_text.isdigit() else 0
    document_type = str(entities.get("document_type", "")).lower()
    recipient = str(entities.get("recipient", "")).strip()

    if urgency == "high":
        score += 20
        reasons.append("Urgent request detected")
        factors.append(
            {
                "factor_name": "Urgency",
                "factor_score": 20,
                "explanation": "Urgent request detected",
            }
        )

    if amount >= 100000:
        score += 30
        reasons.append("Large transfer amount")
        factors.append(
            {
                "factor_name": "Amount",
                "factor_score": 30,
                "explanation": "Large transfer amount",
            }
        )
    elif amount >= 20000:
        score += 15
        reasons.append("Moderate transfer amount")
        factors.append(
            {
                "factor_name": "Amount",
                "factor_score": 15,
                "explanation": "Moderate transfer amount",
            }
        )

    if intent == "verify_document" and document_type == "land_title":
        score += 25
        reasons.append("Land title verification requires extra scrutiny")
        factors.append(
            {
                "factor_name": "Document type",
                "factor_score": 25,
                "explanation": "Land title verification requires extra scrutiny",
            }
        )

    if intent == "send_money" and not recipient:
        score += 15
        reasons.append("Recipient details are missing or unclear")
        factors.append(
            {
                "factor_name": "Recipient clarity",
                "factor_score": 15,
                "explanation": "Recipient details are missing or unclear",
            }
        )

    if intent == "hire_service" and not entities.get("service_type"):
        score += 10
        reasons.append("Service type not specified")
        factors.append(
            {
                "factor_name": "Service clarity",
                "factor_score": 10,
                "explanation": "Service type not specified",
            }
        )

    if returning_customer:
        score -= 15
        reasons.append("Returning customer discount applied")
        factors.append(
            {
                "factor_name": "Customer history",
                "factor_score": -15,
                "explanation": "Returning customer discount applied",
            }
        )

    if score < 0:
        score = 0

    if score <= 30:
        risk_level = "LOW"
    elif score <= 60:
        risk_level = "MEDIUM"
    else:
        risk_level = "HIGH"

    if risk_level == "HIGH":
        trust_level = "HIGH_RISK"
    elif returning_customer:
        trust_level = "TRUSTED"
    else:
        trust_level = "NEW"

    if not factors:
        factors.append(
            {
                "factor_name": "Baseline assessment",
                "factor_score": 0,
                "explanation": "No elevated risk signals detected",
            }
        )

    return RiskResult(
        risk_score=min(score, 100),
        risk_level=risk_level,
        reasons=reasons or ["Routine request with no elevated risk signals"],
        trust_level=trust_level,
        factors=factors,
    )
