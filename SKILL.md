---
name: tst-postmortem-blameless-5whys
description: >-
  Use when: After resolving a production outage, data incident, security near-miss, or severe SLO breach. Produces structured, blameless incident postmortems featuring accurate UTC timelines, 5-Whys root-cause analysis, contributing factors, and prioritized, owner-assigned preventive actions. Produces: Blameless postmortem document with executive summary and quantified impact. | Kích hoạt khi cần: Viết báo cáo sự cố không đổ lỗi với 5-Whys và hành động khắc phục - Xây dựng báo cáo hậu kiểm sự cố có cấu trúc với mốc thời gian UTC chính xác, phân tích gốc rễ 5-Whys, yếu tố góp phần và kế hoạch phòng ngừa có người phụ trách..
---

# Writing Blameless Incident Postmortems with 5-Whys and Action Items (Viết báo cáo sự cố không đổ lỗi với 5-Whys và hành động khắc phục)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Testing, Debugging & Quality | **Repository:** `vbc-official/tst-postmortem-blameless-5whys`
> **VI Summary:** Xây dựng báo cáo hậu kiểm sự cố có cấu trúc với mốc thời gian UTC chính xác, phân tích gốc rễ 5-Whys, yếu tố góp phần và kế hoạch phòng ngừa có người phụ trách.

## 1. When to Use / Khi nào kích hoạt
- After resolving a production outage, data incident, security near-miss, or severe SLO breach.
- When a team needs to turn a chaotic incident chat/log trail into clear systemic improvements.
- Conducting a post-incident review that fixes processes and guardrails rather than blaming individuals.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Assume every engineer acted with good intent given the information, tools, and alerts available at the time.
- Focus on systemic causes (missing guardrails, unclear runbooks, silent failures, missing tests) rather than 'human error'.
- Ground every timeline entry in verified timestamps (UTC), metrics, and log/commit evidence.
- Every root cause must map to concrete, prioritized action items with an owner and target due date.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Incident Metadata** | Incident ID, severity, start/detection/mitigation/resolution timestamps (UTC), and affected services. |
| **Customer Impact** | Duration, % of requests/users affected, failed transactions, or SLO burn. |
| **Event Trail** | Deployments, alerts, Slack/incident channel notes, graphs, and rollback commands. |
| **Mitigation & Fix** | How service was restored and what permanent fix was or will be applied. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- TTD / TTM Metrics: `TTD = Detected_At - Started_At`; `TTM = Mitigated_At - Detected_At`.
- No 'Human Error' Stopping Point: If a 5-Whys chain ends at 'developer made a mistake', ask one more 'Why did the system allow that mistake to reach production?'.
- Actionable Ticket Rule: An action item without an owner and priority is a wish, not an action item.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Blaming an operator for running a command instead of fixing the missing confirmation prompt or staging check.
- [!] Writing a 5-page narrative without a clear UTC timeline or quantified user impact.
- [!] Creating 15 unprioritized action items that sit untouched in the backlog forever.

### Verification Checklist
- [ ] Blameless postmortem document with executive summary and quantified impact.
- [ ] Verified UTC timeline with TTD and TTM metrics.
- [ ] 5-Whys analysis reaching systemic code, test, or operational causes.
- [ ] Prioritized action items with owners, categories (Prevent/Detect/Mitigate), and tracking links.
