#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="122"
SKILL_SLUG="tst-postmortem-blameless-5whys"
REPO_URL="https://github.com/vbc-official/tst-postmortem-blameless-5whys.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Incident Metadata" "Incident ID, severity, start/detection/mitigation/resolution timestamps (UTC), and affected services."
  printf '  - %s: %s\n' "Customer Impact" "Duration, % of requests/users affected, failed transactions, or SLO burn."
  printf '  - %s: %s\n' "Event Trail" "Deployments, alerts, Slack/incident channel notes, graphs, and rollback commands."
  printf '  - %s: %s\n' "Mitigation & Fix" "How service was restored and what permanent fix was or will be applied."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Blameless postmortem document with executive summary and quantified impact."
  printf '%s\n' "2. [ ] Verified UTC timeline with TTD and TTM metrics."
  printf '%s\n' "3. [ ] 5-Whys analysis reaching systemic code, test, or operational causes."
  printf '%s\n' "4. [ ] Prioritized action items with owners, categories (Prevent/Detect/Mitigate), and tracking links."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
