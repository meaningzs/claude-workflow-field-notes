"""Local, synthetic handoff gate; never calls a provider or external service."""
import argparse
import json
from pathlib import Path
import sys

PROMOTED = {"passed", "approval_required", "executing", "verified"}
STATES = PROMOTED | {
    "queued", "running", "review_required", "failed_review",
    "revision", "blocked", "failed", "cancelled",
}


def validate(data):
    """Return a list of validation errors rather than assuming trusted inputs."""
    if not isinstance(data, dict):
        return ["handoff must be an object"]
    errors = []
    required = (
        "task_id", "contract_revision", "producer_model", "reviewer_model",
        "artifact_revision", "status",
    )
    for key in required:
        if not isinstance(data.get(key), str) or not data[key].strip():
            errors.append(f"{key} must be a non-empty string")
    state = data.get("status")
    if not isinstance(state, str) or state not in STATES:
        errors.append("unknown state")
    criteria = data.get("acceptance_criteria")
    if (not isinstance(criteria, list) or not criteria
            or not all(isinstance(i, str) and i.strip() for i in criteria)
            or len(set(criteria)) != len(criteria)):
        errors.append("acceptance_criteria must contain unique non-empty IDs")
        criteria = []
    if not isinstance(state, str) or state not in PROMOTED:
        return errors

    producer = data.get("producer_model")
    reviewer = data.get("reviewer_model")
    if isinstance(producer, str) and isinstance(reviewer, str):
        if producer.strip().casefold() == reviewer.strip().casefold():
            errors.append("producer and reviewer must be independent")
    review = data.get("review")
    if not isinstance(review, dict):
        errors.append("promoted status requires a review object")
    else:
        if review.get("decision") != "pass":
            errors.append("promotion requires a passing review")
        if review.get("reviewer_model") != reviewer:
            errors.append("reviewer identity mismatch")
        if review.get("artifact_revision") != data.get("artifact_revision"):
            errors.append("review revision does not match artifact revision")
        fulfilled = review.get("fulfilled_criteria")
        if (not isinstance(fulfilled, list)
                or not all(isinstance(i, str) for i in fulfilled)
                or set(fulfilled) != set(criteria)):
            errors.append("passing review must cover all required criteria")

    if state in {"executing", "verified"}:
        destination = data.get("destination")
        if not isinstance(destination, str) or not destination.strip():
            errors.append("external action requires a destination")
        if data.get("publication_approved") is not True:
            errors.append("external action requires explicit approval")
    if state == "verified":
        receipt = data.get("receipt")
        if not isinstance(receipt, dict):
            errors.append("verified status requires a receipt")
        else:
            for key in ("destination", "artifact_revision", "receipt_id"):
                if not isinstance(receipt.get(key), str) or not receipt[key].strip():
                    errors.append(f"receipt {key} must be non-empty")
            if receipt.get("destination") != data.get("destination"):
                errors.append("receipt destination mismatch")
            if receipt.get("artifact_revision") != data.get("artifact_revision"):
                errors.append("receipt artifact revision mismatch")
            if receipt.get("outcome") != "verified":
                errors.append("receipt outcome is not verified")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("handoff", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.handoff.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"INPUT ERROR: {exc}", file=sys.stderr)
        return 2
    errors = validate(data)
    if errors:
        print("REJECTED:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("PASS: local envelope checks only; not evidence of real execution.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
