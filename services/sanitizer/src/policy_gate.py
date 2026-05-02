from __future__ import annotations

import re
from dataclasses import dataclass, field

from libs.core_models.python import Classification, PolicyDecision, SanitizationResult


PII_PATTERNS = [
    ("email", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("us_phone", re.compile(r"\b(?:\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b")),
    ("us_ssn", re.compile(r"\b\d{3}-\d{2}-\d{4}\b")),
]

SENSITIVE_KEYWORDS = [
    "api key",
    "access token",
    "database password",
    "connection string",
    "private credential",
]


@dataclass
class TalonPolicyGate:
    redaction_log: list[dict] = field(default_factory=list)

    def sanitize(self, content: str) -> SanitizationResult:
        sanitized = content
        risk_tags: list[str] = []
        decision = PolicyDecision.allow
        classification = Classification.internal
        status = "clean"
        self.redaction_log = []

        for label, pattern in PII_PATTERNS:
            sanitized = self._replace(pattern, sanitized, "[REDACTED_PII]", label)

        lowered = content.lower()
        if any(keyword in lowered for keyword in SENSITIVE_KEYWORDS):
            risk_tags.append("credential_indicator")
            decision = PolicyDecision.review_required
            classification = Classification.restricted
            status = "review_required"

        if self.redaction_log and decision == PolicyDecision.allow:
            decision = PolicyDecision.allow_with_redaction
            classification = Classification.confidential
            status = "redacted"
            risk_tags.append("sensitive_data_redacted")

        return SanitizationResult(
            content_sanitized=sanitized,
            classification=classification,
            sanitization_status=status,
            redaction_log=self.redaction_log,
            risk_tags=risk_tags,
            policy_decision=decision,
        )

    def _replace(self, pattern: re.Pattern, content: str, replacement: str, reason: str) -> str:
        def repl(match: re.Match) -> str:
            self.redaction_log.append({
                "field": "content_raw",
                "original_span": match.group(0)[:6] + "...",
                "replacement_type": "redacted",
                "reason": reason,
            })
            return replacement

        return pattern.sub(repl, content)
