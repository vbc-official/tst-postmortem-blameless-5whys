#!/usr/bin/env python3
"""Python runner and input validator for tst-postmortem-blameless-5whys."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "122",
  "slug": "tst-postmortem-blameless-5whys",
  "title": "Writing Blameless Incident Postmortems with 5-Whys and Action Items",
  "description": "Produces structured, blameless incident postmortems featuring accurate UTC timelines, 5-Whys root-cause analysis, contributing factors, and prioritized, owner-assigned preventive actions.",
  "category": "Testing, Debugging & Quality",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Incident Metadata",
      "detail": "Incident ID, severity, start/detection/mitigation/resolution timestamps (UTC), and affected services."
    },
    {
      "field": "Customer Impact",
      "detail": "Duration, % of requests/users affected, failed transactions, or SLO burn."
    },
    {
      "field": "Event Trail",
      "detail": "Deployments, alerts, Slack/incident channel notes, graphs, and rollback commands."
    },
    {
      "field": "Mitigation & Fix",
      "detail": "How service was restored and what permanent fix was or will be applied."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Quantify Impact and Normalize UTC Timeline",
      "actions": [
        "Convert all timestamps to ISO-8601 UTC and calculate Time to Detect (TTD) and Time to Mitigate (TTM).",
        "State exact customer/business impact without vague hand-waving."
      ]
    },
    {
      "stepTitle": "Perform 5-Whys Root-Cause Analysis",
      "actions": [
        "Start from the user-visible failure and ask 'Why?' iteratively until reaching systemic/process/code guardrails.",
        "Include parallel contributing factors (e.g., why monitoring did not catch it earlier, why rollback took 20 minutes)."
      ]
    },
    {
      "stepTitle": "Evaluate What Went Well and Where We Got Lucky",
      "actions": [
        "Document effective tooling, fast alerts, or runbooks that shortened the outage.",
        "Explicitly note 'where we got lucky' (e.g., low traffic hour, manual catch) as hidden risks."
      ]
    },
    {
      "stepTitle": "Define Prioritized Action Items (Prevent, Detect, Mitigate)",
      "actions": [
        "Create concrete P0/P1/P2 tickets across three buckets: Prevent recurrence, Detect faster, Mitigate faster.",
        "Assign a single owner and target date to every action item; avoid vague 'be more careful' items."
      ]
    },
    {
      "stepTitle": "Review for Blameless Tone and Completeness",
      "actions": [
        "Remove any accusatory phrasing ('Engineer X forgot to...') and reframe around system design ('Deploy pipeline lacked schema check...').",
        "Confirm all action items are tracked in the team's issue tracker."
      ]
    }
  ],
  "rules": [
    "TTD / TTM Metrics: `TTD = Detected_At - Started_At`; `TTM = Mitigated_At - Detected_At`.",
    "No 'Human Error' Stopping Point: If a 5-Whys chain ends at 'developer made a mistake', ask one more 'Why did the system allow that mistake to reach production?'.",
    "Actionable Ticket Rule: An action item without an owner and priority is a wish, not an action item."
  ],
  "pitfalls": [
    "Blaming an operator for running a command instead of fixing the missing confirmation prompt or staging check.",
    "Writing a 5-page narrative without a clear UTC timeline or quantified user impact.",
    "Creating 15 unprioritized action items that sit untouched in the backlog forever."
  ],
  "checklist": [
    "Blameless postmortem document with executive summary and quantified impact.",
    "Verified UTC timeline with TTD and TTM metrics.",
    "5-Whys analysis reaching systemic code, test, or operational causes.",
    "Prioritized action items with owners, categories (Prevent/Detect/Mitigate), and tracking links."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
