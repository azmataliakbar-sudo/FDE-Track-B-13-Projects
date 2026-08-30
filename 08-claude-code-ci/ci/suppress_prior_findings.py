import json
import sys
from pathlib import Path


def finding_key(finding):
    return (
        finding["file"].strip().lower(),
        finding["category"].strip().lower(),
        " ".join(finding["title"].strip().lower().split()),
    )


def main():
    if len(sys.argv) != 3:
        print("Usage: python suppress_prior_findings.py <review.json> <prior.json>")
        return 2

    review_path = Path(sys.argv[1])
    prior_path = Path(sys.argv[2])

    review = json.loads(review_path.read_text(encoding="utf-8"))
    prior = json.loads(prior_path.read_text(encoding="utf-8"))

    prior_keys = {
        finding_key(finding)
        for finding in prior.get("findings", [])
        if finding.get("status") in {"accepted", "resolved"}
    }

    current_findings = review.get("findings", [])

    unsuppressed = [
        finding
        for finding in current_findings
        if finding_key(finding) not in prior_keys
    ]

    output = {
        "findings": unsuppressed
    }

    print(json.dumps(output, indent=2))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

