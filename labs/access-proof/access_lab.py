"""Offline teaching model; no SDK, network, credentials, or tenant operations."""
import json
from pathlib import Path

STATES = {"enabled", "disabled", "report-only"}


def evaluate(case):
    """Evaluate an explicit synthetic snapshot, not real Conditional Access."""
    labels = ("id", "persona", "device_label", "resource")
    required = {*labels, "account_enabled", "assigned", "device", "policies"}
    if not required <= case.keys():
        raise ValueError("missing case fields")
    if any(not isinstance(case[key], str) or not case[key] for key in labels):
        raise ValueError("evidence labels must be nonempty strings")
    if type(case["account_enabled"]) is not bool or type(case["assigned"]) is not bool:
        raise ValueError("account_enabled and assigned must be booleans")
    device = case["device"]
    if set(device) != {"enrolled", "compliance", "app_protected"}:
        raise ValueError("device requires enrolled, compliance, app_protected")
    if type(device["enrolled"]) is not bool or type(device["app_protected"]) is not bool:
        raise ValueError("device flags must be booleans")
    if device["compliance"] not in {"compliant", "noncompliant", "unknown"}:
        raise ValueError("invalid compliance")
    if not device["enrolled"] and device["compliance"] == "compliant":
        raise ValueError("this lab requires enrollment for compliant state")
    results, enforced, unknown = [], [], []
    names = set()
    for policy in case["policies"]:
        if set(policy) != {"name", "state", "included", "excluded", "control"}:
            raise ValueError("invalid policy fields")
        name = policy["name"]
        if not isinstance(name, str) or not name or name in names:
            raise ValueError("policy names must be unique and nonempty")
        names.add(name)
        if policy["state"] not in STATES or policy["control"] not in {"block", "require-compliant"}:
            raise ValueError("invalid state/control")
        if any(type(policy[key]) is not bool for key in ("included", "excluded")):
            raise ValueError("scope flags must be booleans")
        if policy["state"] == "disabled":
            result = "disabled"
        elif not policy["included"] or policy["excluded"]:
            result = "not-applied"
        else:
            if policy["control"] == "block":
                result = "block"
            elif device["compliance"] == "unknown":
                result = "insufficient-evidence"
            else:
                result = "satisfied" if device["compliance"] == "compliant" else "block"
            if policy["state"] == "report-only":
                result = "would-" + result
            elif result == "block":
                enforced.append(name)
            elif result == "insufficient-evidence":
                unknown.append(name)
        results.append({"policy": name, "result": result})
    reasons = []
    if not case["account_enabled"]:
        reasons.append("account-disabled")
    if not case["assigned"]:
        reasons.append("app-unassigned")
    reasons.extend("policy:" + name for name in enforced)
    decision = "deny" if reasons else "insufficient-evidence" if unknown else "allow"
    if decision == "insufficient-evidence":
        reasons.extend("unknown-compliance:" + name for name in unknown)
    return {**{key: case[key] for key in labels}, "evidence_type": "OFFLINE_SIMULATION",
            "decision": decision, "reasons": reasons, "policy_results": results}


def load_cases():
    return json.loads(Path(__file__).with_name("cases.json").read_text())


if __name__ == "__main__":
    print(json.dumps([evaluate(c) for c in load_cases()], indent=2))
