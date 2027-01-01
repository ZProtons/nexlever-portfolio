# Quest 8: AI Monitoring Assistant (Advanced — 300 XP)

**Status:** ✅ Complete  
**Brand:** Notion (Productivity SaaS)  
**Period:** 7-day simulation (Dec 26, 2026 – Jan 1, 2027)  
**Total XP:** 300

---

## 🎯 Mission

Build a workflow that collects a brand's daily signals (site traffic, new reviews, social mentions), has AI summarise them, and drafts an action list for a human to approve.

---

## 📦 Deliverables

| File | Description |
|------|-------------|
| `report_latest.html` | **Live daily report** (responsive, dark theme, Tailwind CSS) — open in browser |
| `report_latest.pdf` | **PDF export** of latest report (print-optimized) |
| `ai_monitoring_workbook.xlsx` | **8-sheet Excel workbook** with all data, actions, workflow architecture, implementation guide |
| `workflow_diagram.md` | **Mermaid diagram** of the full 7-stage pipeline |
| `daily_signals_sample.json` | 7 days of simulated raw signals (traffic, reviews, social, alerts) |
| `daily_analyses.json` | 7 days of AI analysis output (insights + action items) |
| `report_YYYY-MM-DD.html/.pdf` | Historical reports for each day |
| `report_template.html` | Jinja2-ready HTML template for report generation |

---

## 🏗️ Architecture: 7-Stage Pipeline

```
┌─────────────┐   ┌──────────────┐   ┌─────────────┐   ┌──────────────┐   ┌─────────────┐   ┌────────────────┐   ┌──────────────┐
│  COLLECT    │──▶│  NORMALIZE   │──▶│  AI ANALYZE │──▶│  GENERATE    │──▶│  DELIVER     │──▶│  HUMAN REVIEW  │──▶│  LEARN       │
│  (GA4,      │   │  (Schema,    │   │  (Traffic,  │   │  ACTIONS     │   │  (HTML, PDF, │   │  (Approve/    │   │  (Retrain,   │
│   Reviews,  │   │   Anomaly,   │   │   Review,   │   │  (Rule +     │   │   Excel,     │   │   Defer/      │   │   Tune,      │
│   Social)   │   │   Enrich)    │   │   Social,   │   │   LLM)       │   │   Slack)     │   │   Dismiss)    │   │   Quality)   │
└─────────────┘   └──────────────┘   └─────────────┘   └──────────────┘   └─────────────┘   └────────────────┘   └──────────────┘
```

See `workflow_diagram.md` for detailed Mermaid diagram.

---

## 📊 Sample Output (Jan 1, 2027)

### Executive Summary
> **2027-01-01**: 11,863 sessions, 2.82% CR, $559K revenue | 🟢 **Normal operations** | 0 alerts triggered

### Key Insights
- ✅ **Traffic Stable**: Sessions +1.2% vs 7-day avg
- ✅ **CR Stable**: Conversion rate +3.1% vs 7-day avg  
- 📝 **1 new review**, avg rating: 4.0/5 (1👍 0😐 0👎)
- 💬 **10 mentions** across 4 platforms, 2,847 total engagement (6👍 2👎)
- 🏢 **1 enterprise mention** — monitor closely
- 💡 **2 feature request(s)** from community

### Action Items (0 — All Clear)
No actions required today. All signals within normal ranges.

---

## ⚡ High-Risk Day Example (Dec 26, 2026)

### Executive Summary
> **2026-12-26**: 8,223 sessions, 1.12% CR, $382K revenue | 🔴 **HIGH RISK DAY** — Immediate attention required | 2 alerts triggered

### Alerts Triggered
| Severity | Rule | Message |
|----------|------|---------|
| 🔴 Critical | Traffic Drop Alert | Sessions -31.5% vs 7-day avg |
| 🔴 Critical | Conversion Drop Alert | Conversion rate -60.1% vs 7-day avg |

### Actions Generated (4)
| Priority | Category | Title | Owner | Due |
|----------|----------|-------|-------|-----|
| P0 | Traffic | Investigate traffic drop root cause | Analytics/Engineering | Today |
| P0 | Conversion | Diagnose conversion rate collapse | Product/Engineering | Today |
| P0 | Crisis/Reputation | Address viral negative Twitter mention (342 engagement) | PR/Support/Engineering | Within 2 hours |
| P1 | Enterprise Success | Enterprise escalation: LinkedIn complaint from IT Director | Customer Success/Enterprise PM | Today |

---

## 🛠️ Quick Start (Simulated Mode)

```bash
# 1. Install dependencies
pip install openpyxl weasyprint jinja2

# 2. Generate signals (already done)
python generate_signals.py        # → daily_signals_sample.json

# 3. Run AI analysis (already done)
python analyze_signals.py         # → daily_analyses.json

# 4. Render reports (already done)
python render_reports.py          # → report_YYYY-MM-DD.html + .pdf

# 5. View latest report
open report_latest.html           # Browser (Ctrl+P to save as PDF)
```

---

## 🏭 Production Architecture

| Component | Technology | Frequency |
|-----------|------------|-----------|
| **GA4 Collector** | GA4 Data API v1 (`run_report`) | Daily 06:00 UTC |
| **Reviews Collector** | G2/Capterra RSS + TrustRadius API + App Store Connect | Every 4 hours |
| **Social Collector** | Twitter API v2, Reddit Pushshift, LinkedIn API | Every 15 min |
| **Normalization** | Apache Beam / dbt → BigQuery/Snowflake | Continuous |
| **AI Analysis** | Vertex AI / Bedrock / Azure OpenAI (GPT-4o-mini) | Daily |
| **Report Generation** | Jinja2 → HTML → WeasyPrint → PDF | Daily 07:00 UTC |
| **Delivery** | Slack webhook / SendGrid Email / Teams | Daily |
| **Human Review UI** | React + Linear/Jira/Asana API | On-demand |

### Cost Estimate (Monthly)
- GA4 API: Free (quotas)
- Twitter API: $100–5,000 (tier dependent)
- Reddit/LinkedIn: Free (rate limited)
- LLM (GPT-4o-mini): ~$5–20 for daily analysis
- Hosting (Cloud Run): ~$10–50
- **Total: ~$150–5,000/mo** depending on social volume

---

## 🔑 Key Features

1. **Deterministic + LLM Hybrid** — Rule-based actions for P0 alerts (reliable), LLM for nuanced drafting
2. **Structured LLM Output** — JSON schema enforcement via `response_format` — no fragile text parsing
3. **Human-in-the-Loop Required** — No auto-execution; every action requires human approval
4. **Full Audit Trail** — Every decision logged for retraining and compliance
5. **Cost Control** — GPT-4o-mini (~$0.15/1M tokens), batch processing, caching
6. **Observability** — End-to-end latency < 30 min, collector health dashboards, AI quality metrics

---

## 📈 Excel Workbook Contents (8 Sheets)

1. **Daily Summary** — 7-day dashboard with risk, KPIs, top alerts/actions
2. **Traffic Details** — Full GA4 breakdown by source/device with vs-7d-avgs
3. **Reviews Detail** — All 18 reviews with sentiment, topics, text
4. **Social Mentions Detail** — All 42 mentions with platform, engagement, sentiment
5. **Alerts Log** — All 17 triggered alerts with severity, metric, message
6. **Action Items Log** — All 16 actions with priority, owner, due date, status
7. **Workflow Architecture** — Component-by-component documentation
8. **Implementation Guide** — Quick start + production architecture + costs

---

## 🔗 Live Demo

**Latest Report:** Open `report_latest.html` in browser  
**GitHub:** https://github.com/ZProtons/nexlever-portfolio/tree/main/quest8

---

## 📱 LinkedIn Post Template

---

🤖 **Quest 8 complete: AI Monitoring Assistant** (300 XP)

Built a 7-stage daily monitoring workflow for Notion (productivity SaaS):

**Pipeline:** GA4 + Reviews + Social → Normalize → AI Analyze → Generate Actions → Human Review → Learn

**What it does every morning:**
1. Collects site traffic (GA4), new reviews (G2/Capterra/App Store), social mentions (Twitter/Reddit/LinkedIn)
2. Normalizes, enriches with sentiment + topics, detects anomalies
3. AI analyzes: traffic trends, review sentiment, social virality, cross-signal correlations
4. Generates prioritized action list (P0-P3) with owners, due dates, draft responses
5. Delivers HTML/PDF/Excel report + Slack notification
6. Human reviews: Approve/Defer/Dismiss → syncs to Linear/Jira
7. Weekly retraining on human decisions, monthly rule tuning

**Sample high-risk day (Dec 26):** 
- 🔴 Traffic -31.5%, CR -60.1% vs 7-day avg
- 🔴 Viral negative tweet (342 engagement) + enterprise complaint
- → 4 actions: investigate traffic, diagnose CR, crisis response, enterprise escalation

**Deliverables:** Live HTML dashboard, PDF report, 8-sheet Excel workbook, Mermaid architecture diagram, production implementation guide.

Full repo: https://github.com/ZProtons/nexlever-portfolio/tree/main/quest8

Thanks @NexLever — 8 quests down (1,500 XP)! 🚀

#AIMonitoring #AnalyticsEngineering #DataEngineering #LLMOps #HumanInTheLoop #Notion #ProductAnalytics #NexLever

---

**Posting:**
1. Paste above
2. Type `@NexLever` → select their page
3. Attach: `ai_monitoring_report_latest.pdf` (📄) and/or `ai_monitoring_workbook.xlsx` (📊)
4. Link: https://github.com/ZProtons/nexlever-portfolio/tree/main/quest8

---

## 📚 Related Quests

- Quest 1: GA4 Setup (100 XP)
- Quest 2: Traffic Anomaly Analysis (100 XP)  
- Quest 3: Social Listening (100 XP)
- Quest 4: Monitoring Dashboard (200 XP)
- Quest 5: Alert Rules (200 XP)
- Quest 6: AI Review Triage (200 XP)
- Quest 7: Conversion Drop Investigation (300 XP)
- **Quest 8: AI Monitoring Assistant (300 XP)** ← **THIS QUEST**

**Total Portfolio XP: 1,500**
