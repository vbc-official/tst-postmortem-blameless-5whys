#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
