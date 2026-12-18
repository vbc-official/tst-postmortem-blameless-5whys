# Writing Blameless Incident Postmortems with 5-Whys and Action Items (Viết báo cáo sự cố không đổ lỗi với 5-Whys và hành động khắc phục)

> **Category / Danh mục:** Testing, Debugging & Quality | **Repository:** `vbc-official/tst-postmortem-blameless-5whys` | **License:** MIT

- **EN:** Produces structured, blameless incident postmortems featuring accurate UTC timelines, 5-Whys root-cause analysis, contributing factors, and prioritized, owner-assigned preventive actions.
- **VI:** **Viết báo cáo sự cố không đổ lỗi với 5-Whys và hành động khắc phục** - Xây dựng báo cáo hậu kiểm sự cố có cấu trúc với mốc thời gian UTC chính xác, phân tích gốc rễ 5-Whys, yếu tố góp phần và kế hoạch phòng ngừa có người phụ trách.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Writing Blameless Incident Postmortems with 5-Whys and Action Items** (**Viết báo cáo sự cố không đổ lỗi với 5-Whys và hành động khắc phục**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- After resolving a production outage, data incident, security near-miss, or severe SLO breach.
- When a team needs to turn a chaotic incident chat/log trail into clear systemic improvements.
- Conducting a post-incident review that fixes processes and guardrails rather than blaming individuals.

**Sample Prompts (EN / VI):**
- *"Use `tst-postmortem-blameless-5whys` to execute Writing Blameless Incident Postmortems with 5-Whys and Action Items for my current project."*
- *"Áp dụng skill `tst-postmortem-blameless-5whys` (Viết báo cáo sự cố không đổ lỗi với 5-Whys và hành động khắc phục) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Writing Blameless Incident Postmortems with 5-Whys and Action Items."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Assume every engineer acted with good intent given the information, tools, and alerts available at the time.
- Focus on systemic causes (missing guardrails, unclear runbooks, silent failures, missing tests) rather than 'human error'.
- Ground every timeline entry in verified timestamps (UTC), metrics, and log/commit evidence.
- Every root cause must map to concrete, prioritized action items with an owner and target due date.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Incident Metadata** | Incident ID, severity, start/detection/mitigation/resolution timestamps (UTC), and affected services. |
| **Customer Impact** | Duration, % of requests/users affected, failed transactions, or SLO burn. |
| **Event Trail** | Deployments, alerts, Slack/incident channel notes, graphs, and rollback commands. |
| **Mitigation & Fix** | How service was restored and what permanent fix was or will be applied. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Incident Metadata": "<Incident ID, severity, start/detection/mitigatio>",
  "Customer Impact": "<Duration, % of requests/users affected, failed t>",
  "Event Trail": "<Deployments, alerts, Slack/incident channel note>",
  "Mitigation & Fix": "<How service was restored and what permanent fix >"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Quantify Impact and Normalize UTC Timeline
  - Convert all timestamps to ISO-8601 UTC and calculate Time to Detect (TTD) and Time to Mitigate (TTM).
  - State exact customer/business impact without vague hand-waving.

### Step 2: Perform 5-Whys Root-Cause Analysis
  - Start from the user-visible failure and ask 'Why?' iteratively until reaching systemic/process/code guardrails.
  - Include parallel contributing factors (e.g., why monitoring did not catch it earlier, why rollback took 20 minutes).

### Step 3: Evaluate What Went Well and Where We Got Lucky
  - Document effective tooling, fast alerts, or runbooks that shortened the outage.
  - Explicitly note 'where we got lucky' (e.g., low traffic hour, manual catch) as hidden risks.

### Step 4: Define Prioritized Action Items (Prevent, Detect, Mitigate)
  - Create concrete P0/P1/P2 tickets across three buckets: Prevent recurrence, Detect faster, Mitigate faster.
  - Assign a single owner and target date to every action item; avoid vague 'be more careful' items.

### Step 5: Review for Blameless Tone and Completeness
  - Remove any accusatory phrasing ('Engineer X forgot to...') and reframe around system design ('Deploy pipeline lacked schema check...').
  - Confirm all action items are tracked in the team's issue tracker.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- TTD / TTM Metrics: `TTD = Detected_At - Started_At`; `TTM = Mitigated_At - Detected_At`.
- No 'Human Error' Stopping Point: If a 5-Whys chain ends at 'developer made a mistake', ask one more 'Why did the system allow that mistake to reach production?'.
- Actionable Ticket Rule: An action item without an owner and priority is a wish, not an action item.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Blaming an operator for running a command instead of fixing the missing confirmation prompt or staging check.
- [!] Writing a 5-page narrative without a clear UTC timeline or quantified user impact.
- [!] Creating 15 unprioritized action items that sit untouched in the backlog forever.

### Verification Checklist
- [ ] Blameless postmortem document with executive summary and quantified impact.
- [ ] Verified UTC timeline with TTD and TTM metrics.
- [ ] 5-Whys analysis reaching systemic code, test, or operational causes.
- [ ] Prioritized action items with owners, categories (Prevent/Detect/Mitigate), and tracking links.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/tst-postmortem-blameless-5whys.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\tst-postmortem-blameless-5whys` (Windows) or `~/.gemini/config/plugins/tst-postmortem-blameless-5whys` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/tst-postmortem-blameless-5whys/` into `.agents/skills/tst-postmortem-blameless-5whys` or `.claude/skills/tst-postmortem-blameless-5whys`.

### Repository Layout / Cấu trúc tệp
```text
tst-postmortem-blameless-5whys/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/tst-postmortem-blameless-5whys/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
