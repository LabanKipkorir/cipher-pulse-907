"""Cipher Pulse - defensive authentication log triage."""
import json
from collections import Counter


def analyze(events):
    failures = Counter(e.get("user") for e in events if e.get("outcome") == "failure")
    return [{"event": e, "reason": "Repeated failed sign-ins"} for e in events if failures[e.get("user")] >= 5]


if __name__ == "__main__":
    print(json.dumps(analyze([{"user": "demo", "outcome": "failure"}] * 5), indent=2))
