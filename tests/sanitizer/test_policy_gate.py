from __future__ import annotations

from services.sanitizer.src.policy_gate import TalonPolicyGate
from libs.core_models.python import PolicyDecision


def test_policy_gate_redacts_email() -> None:
    gate = TalonPolicyGate()
    result = gate.sanitize("Contact founder@example.com for intake.")
    assert "[REDACTED_PII]" in result.content_sanitized
    assert result.policy_decision == PolicyDecision.allow_with_redaction


def test_policy_gate_marks_credential_indicator_for_review() -> None:
    gate = TalonPolicyGate()
    result = gate.sanitize("This message mentions an api key without exposing a value.")
    assert result.policy_decision == PolicyDecision.review_required
    assert "credential_indicator" in result.risk_tags
