from __future__ import annotations

import json
import os
import re
from dataclasses import dataclass
from typing import Any
from urllib import request as urlrequest

from apps.ai_engine.prompts import build_system_prompt, build_user_prompt


@dataclass
class ProviderResult:
    intent: str
    confidence: float
    entities: dict[str, Any]
    workflow_steps: list[str]


def _strip_code_fences(content: str) -> str:
    content = content.strip()
    if content.startswith("```"):
        content = re.sub(r"^```(?:json)?\s*", "", content.strip(), flags=re.I)
        content = re.sub(r"\s*```$", "", content.strip())
    return content.strip()


def _safe_json_loads(content: str) -> dict[str, Any] | None:
    try:
        return json.loads(_strip_code_fences(content))
    except Exception:
        return None


def _call_openai_compatible(raw_request: str) -> dict[str, Any] | None:
    api_url = os.environ.get("LLM_BASE_URL")
    api_key = os.environ.get("LLM_API_KEY")
    model = os.environ.get("LLM_MODEL", "gpt-4o-mini")
    if not api_url or not api_key:
        return None

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": build_system_prompt()},
            {"role": "user", "content": build_user_prompt(raw_request)},
        ],
        "temperature": 0,
        "response_format": {"type": "json_object"},
    }

    req = urlrequest.Request(
        api_url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )

    try:
        with urlrequest.urlopen(req, timeout=20) as response:
            provider_payload = json.loads(response.read().decode("utf-8"))
    except Exception:
        return None

    content = None
    if isinstance(provider_payload, dict):
        choices = provider_payload.get("choices") or []
        if choices:
            message = choices[0].get("message", {})
            content = message.get("content")

    if isinstance(content, dict):
        return content
    if isinstance(content, str):
        return _safe_json_loads(content)
    return None


def get_llm_extraction(raw_request: str) -> ProviderResult | None:
    provider_name = os.environ.get("LLM_PROVIDER", "openai_compatible").lower()
    if provider_name != "openai_compatible":
        return None

    data = _call_openai_compatible(raw_request)
    if not data:
        return None

    intent = str(data.get("intent") or "").strip()
    confidence = float(data.get("confidence") or 0)
    entities = data.get("entities") or {}
    workflow_steps = data.get("workflow_steps") or []

    if not intent or not isinstance(entities, dict) or not isinstance(workflow_steps, list):
        return None

    return ProviderResult(
        intent=intent,
        confidence=confidence,
        entities=entities,
        workflow_steps=[str(step) for step in workflow_steps if str(step).strip()],
    )
