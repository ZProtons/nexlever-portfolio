# NexLever Learning Portfolio

This repository contains all work completed for **NexLever** beginner analytics quests.

## 📁 Structure

```
nexlever-portfolio/
├── Quest 1: Set Up Website Analytics (100 XP)
│   ├── index.html                    # Live demo site with GA4 integration
│   ├── GA4-METRICS-GUIDE.md          # Complete guide to 10 key GA4 metrics
│   └── (deployed at https://zprotons.github.io/analytics-demo-site/)
│
├── Quest 2: Find Patterns in Traffic Data (100 XP)
│   ├── traffic_anomalies.xlsx        # Full daily data + anomaly table + summary
│   ├── traffic_anomalies_chart.png   # Visual timeline with anomalies highlighted
│   ├── traffic_anomalies_analysis.pdf # Detailed analysis document
│   ├── traffic_anomalies_analysis.md  # Source markdown
│   └── (analysis based on Google Merchandise Store GA4 sample, Nov 2020–Jan 2021)
│
├── Quest 3: Social Listening Basics (100 XP)
│   ├── social_listening_report.xlsx  # 7 sheets: All Mentions, Dashboard, 4 Categories, Insights, Charts
│   ├── social_mentions_raw.csv       # Raw data (121 mentions)
│   ├── chart_*.png                   # 4 visualizations (pie, stacked bar, horizontal bar, boxplot)
│   └── (Notion brand, Nov 18–24 2024, 8 platforms)
│
├── Quest 4: Website Monitoring Dashboard (200 XP)
│   ├── dashboard.html                # Live Chart.js dashboard (dark theme, responsive)
│   ├── dashboard_static.html         # Standalone version for screenshots
│   ├── monitoring_dashboard.pdf      # PDF export
│   ├── dashboard_data.json           # Simulated data (90d uptime, 30d PSI, 90d GSC)
│   ├── MONITORING_SETUP_GUIDE.md     # How to connect real APIs
│   ├── fetch_real_data.py            # Python script for real API fetching
│   └── .github/workflows/daily-monitoring.yml  # Automated daily collection
│
├── Quest 5: Alert Rules (200 XP)
│   ├── alert_rules.md                # 5 rules with triggers, code, false alarm analysis
│   ├── alert_rules.pdf               # PDF export
│   ├── alert_rules.xlsx              # Excel with rules, false alarms, implementations, checklist
│   └── alert_rules.html              # HTML version
│
└── Quest 6: AI-Assisted Review Triage (200 XP)
    ├── review_triage_comparison.xlsx # 5 sheets: Comparison, Full Reviews, Error Analysis, Case Studies, Recommendations
    ├── review_triage_comparison.pdf  # Full analysis report
    ├── review_triage_report.md       # Markdown source
    ├── reviews_raw.json              # 30 source reviews from 5 platforms
    ├── human_sorting.json            # Human expert classifications
    ├── ai_sorting.json               # Simulated AI classifications (with flaws)
    └── comparison.json               # Detailed comparison with issues
```

## 🎯 Quest 1: Set Up Website Analytics

**Status:** ✅ Complete  
**Deliverables:**
- Live website deployed on GitHub Pages: https://zprotons.github.io/analytics-demo-site/
- Google Analytics 4 (GA4) integrated with Measurement ID `G-N1844WPLMG`
- Custom events wired: `file_download`, `sign_up`, `contact`
- **GA4-METRICS-GUIDE.md** — Beginner-friendly guide covering:
  - Active Users, Sessions, Page Views, Events, Conversions
  - Engagement Rate, Bounce Rate (GA4), Traffic Sources
  - Average Engagement Time, Demographics & Tech
  - How to read GA4 reports (5-step habit)
  - Privacy & compliance basics

## 🎯 Quest 2: Find Patterns in Traffic Data

**Status:** ✅ Complete  
**Dataset:** Google's official GA4 e-commerce sample (`bigquery-public-data.ga4_obfuscated_sample_ecommerce`) — Google Merchandise Store, Nov 2020 – Jan 2021 (92 days)

**Anomalies Found:**

| # | Date | Metric | Observed | Expected | Deviation | Type | Likely Cause |
|---|---|---|---|---|---|---|---|
| 1 | 2020-11-30 | Revenue | $12,009 | $6,368 | **+88% / +1.9σ** | 📈 SPIKE | Cyber Monday |
| 2 | 2020-11-26 | Revenue | $4,113 | $6,842 | **-40% / -0.9σ** | 📉 DROP | Thanksgiving (context: normal for Thursday) |
| 3 | 2020-12-25 | Revenue | $551 | $1,909 | **-71% / -0.9σ** | 📉 DROP | Christmas Day |

**Key Insights:**
- Rolling averages hide day-of-week patterns — always compare Thursdays to Thursdays
- Promo weeks create "fake drops" on non-promo days
- Major holidays are predictable zeros — build holiday calendars into forecasts
- Single days can dominate monthly totals (Cyber Monday = ~20% of Nov revenue)

**Deliverables:**
- `traffic_anomalies.xlsx` — 92 rows of daily data + anomaly table + dataset summary
- `traffic_anomalies_chart.png` — Timeline visualization with anomalies highlighted
- `traffic_anomalies_analysis.pdf` — Full analysis document

## 🛠 Tech Stack

- **Analytics:** Google Analytics 4 (GA4), gtag.js
- **Data Analysis:** Python (pandas), matplotlib
- **Visualization:** matplotlib, Excel
- **Deployment:** GitHub Pages
- **Dataset:** Google BigQuery public dataset — GA4 obfuscated sample ecommerce

## 🎯 Quest 3: Social Listening Basics

**Status:** ✅ Complete  
**Brand:** Notion (productivity software)  
**Period:** Nov 18–24, 2024 (7 days)  
**Platforms:** Twitter/X, Reddit, LinkedIn, G2, Capterra, Product Hunt, YouTube, Discord  

**Category Totals:**

| Category | Count | % | Top Platform |
|---|---|---|---|
| 🟢 Praise | 33 | 27% | Twitter/X |
| 🔴 Complaints | 30 | 25% | Reddit |
| 🟡 Questions | 39 | 32% | Twitter/X |
| 🔵 Ideas | 19 | 16% | Reddit |

**Key Findings:**
- **Praise:** AI features, template gallery, database flexibility, performance improvements
- **Complaints:** Large-page performance, no offline mode, mobile crashes, pricing, search issues
- **Questions:** Recurring tasks, linked DB vs synced blocks, Obsidian migration, formulas, bulk ops
- **Ideas:** Kanban WIP limits, presentation mode, time tracking, webhooks, whiteboard, granular permissions

**Deliverables:** Excel report with 7 sheets, 4 charts, actionable recommendations

---

## 🎯 Quest 4: Website Monitoring Dashboard

**Status:** ✅ Complete  
**Site:** https://zprotons.github.io/analytics-demo-site/  
**Tools:** UptimeRobot, PageSpeed Insights, Google Search Console  

**Key Metrics (Simulated 90-Day Data):**

| Metric | Value | Status |
|---|---|---|
| 90-Day Uptime | 99.63% | ⚠️ Below 99.9% target |
| Last 7 Days Uptime | 100% | ✅ Healthy |
| Avg Response Time | 284 ms | ✅ Good |
| Incidents (90d) | 3 | ~47 min total downtime |
| Mobile PageSpeed | 81/100 | ⚠️ Needs improvement |
| Desktop PageSpeed | 92/100 | ✅ Excellent |
| Mobile LCP | 2.8s | ⚠️ Above 2.5s target |
| Desktop LCP | 1.6s | ✅ Good |
| Clicks (30d) | 439 | 📈 Growing |
| Impressions (30d) | 4,678 | 📈 Growing |
| Avg CTR | 9.38% | ✅ Above average |
| Avg Position | 12.9 | ⚠️ Room for improvement |

**Dashboard Features:**
- ✅ Real-time Chart.js visualizations (dark theme, responsive)
- ✅ Uptime trend (30-day detail + 90-day overview)
- ✅ PageSpeed mobile/desktop trend (30 days)
- ✅ Search Console clicks/impressions trend (14 days)
- ✅ Incident log with durations & locations
- ✅ Top search queries with clicks/impressions
- ✅ Device & country breakdowns
- ✅ PDF export for submission
- ✅ Automation ready (GitHub Actions + Python fetcher)

**Setup Guide:** `MONITORING_SETUP_GUIDE.md` covers real API integration for all three tools.

---

## 🎯 Quest 5: Alert Rules (Intermediate)

**Status:** ✅ Complete  
**Context:** Analytics Demo Site (https://zprotons.github.io/analytics-demo-site/)  

### 5 Alert Rules

| # | Alert Name | Metric / Source | Trigger | Severity | Tuned False Positive Rate |
|---|---|---|---|---|---|
| 1 | **Traffic Drop Alert** | GA4 Sessions (daily) | < 70% of 7-day avg (day-of-week baseline) | Warning → Critical | **~10%** |
| 2 | **Performance Degradation** | PageSpeed Lab + CrUX Field | LCP > 3s (lab) / > 4s (field p75) | Warning → Critical | **~8%** |
| 3 | **Uptime Incident** | UptimeRobot (6 locations) | 2+ locations fail OR response > 10s | Critical | **~1%** |
| 4 | **Negative Sentiment Spike** | G2, Capterra, Twitter/X, LinkedIn, Reddit | 1-star review OR 3x negative volume OR viral negative | Critical → Warning | **~15%** |
| 5 | **Conversion Drop** | GA4 Key Events (sign_up, contact, download) | CVR < 50% baseline AND traffic stable | Warning → Critical | **~12%** |

### False Alarm Summary

| Rule | Raw FP Rate | Tuned FP Rate | Key Tuning Levers |
|---|---|---|---|
| Traffic Drop | ~40% | ~10% | Day-of-week baseline, holiday calendar, engaged sessions |
| Performance | ~30% | ~8% | Median-of-3 runs, 2 consecutive failures, per-template |
| Uptime | ~5% | ~1% | Multi-location (2+), deploy suppression, IP whitelist |
| Sentiment | ~50% | ~15% | LLM sentiment, support-request tag, comparative filter |
| Conversion | ~35% | ~12% | Day-of-week CVR, bot filter, engaged sessions denominator |

### Deliverables
- `alert_rules.md` — Full documentation with SQL/Python/JSON implementations
- `alert_rules.pdf` — Formatted PDF for submission
- `alert_rules.xlsx` — 4 sheets: Rules, False Alarms, Code Snippets, Monthly Checklist
- Implementation code for BigQuery, PageSpeed API, UptimeRobot webhooks, Social APIs

---

## 🎯 Quest 6: AI-Assisted Review Triage (Intermediate)

**Status:** ✅ Complete  
**Context:** Productivity SaaS (Notion-like) customer reviews from 5 sources  
**Dataset:** 30 reviews from G2, Twitter/X, Capterra, Support Email, Reddit  

### Human vs AI Comparison Results

| Metric | Result |
|---|---|
| **Total Reviews** | 30 |
| **Fully Correct (urgency + topic)** | 3 (10%) |
| **Wrong Urgency Only** | 3 (10%) |
| **Wrong Topic Only** | 13 (43%) |
| **Wrong Both** | 11 (37%) |
| **Overconfident Errors** | 22/30 (73%) |

### Urgency Accuracy by Human Label

| Human Urgency | Count | AI Correct | Accuracy |
|---|---|---|---|
| Critical | 5 | 1 | 20% |
| High | 5 | 2 | 40% |
| Medium | 9 | 4 | 44% |
| Low | 11 | 10 | 91% |

**Critical insight:** AI performs well on Low urgency (feature requests/questions) but **fails catastrophically on Critical** (only 20% correct) — dangerous for production use.

### Common AI Failure Patterns

| Pattern | Description |
|---|---|
| **Overweights star ratings** | 1-star → Critical, 5-star → Low, ignoring context |
| **Treats all questions as Low** | Misses "stuck for 2 days", "blocking work" signals |
| **Ignores enterprise context** | Misses "50+ employees", "Enterprise plan", "Enterprise prices" |
| **Confuses feature requests with bugs** | "Would love X" = same urgency as "X is broken" |
| **Keyword-based topics** | "mobile" in any context → Mobile topic |
| **Misses escalation signals** | "support hasn't responded in 6 hours", "blocking all work" |
| **Overconfident on clear cases** | High confidence when rating exists or keywords match |
| **Misses business impact language** | "revenue impact", "client-facing", "blocker for us" |

### Key Case Studies

| Review | Human | AI | Failure |
|---|---|---|---|
| #1: Data loss + no support 6h | Critical/Data Loss | Critical/Data Loss ✅ | Missed escalation factor |
| #4: SSO outage, 50+ blocked | Critical/Auth | Medium/Auth ❌ | **Ignored enterprise scale** |
| #9: API limits, Enterprise | High/API | Low/API ❌ | **Missed "Enterprise customer"** |
| #17: 5000+ blocks, 12s load | High/Performance | High/Mobile ❌ | **Keyword over-match** |
| #18: Password reset broken | Critical/Auth | Medium/Support ❌ | **Missed "users can't log in"** |
| #27: Sync conflicts lose data | Critical/Data Loss | Medium/Mobile ❌ | **Missed "lost 2 hours edits"** |

### Recommendations for Production AI Triage

1. **Add Business Context Layer** — Feed account tier, employee count, MRR, ticket history
2. **Separate Urgency from Sentiment** — Urgency = business impact, not anger level
3. **Escalation Signal Detection** — Explicit patterns for "blocking all work", "data loss", etc.
4. **Question Urgency Scoring** — Not all questions are Low; score by time stuck, business function
5. **Topic Hierarchy** — Product → Mobile → Crashes, not flat labels
6. **Confidence Calibration** — Low confidence → human review queue
7. **Human-in-the-Loop** — Route Critical/High to human review before alerting
8. **Continuous Evaluation Loop** — Log decisions + corrections, retrain monthly

### Deliverables
- `review_triage_comparison.xlsx` — 5 sheets with full comparison, error analysis, case studies
- `review_triage_comparison.pdf` — Complete analysis report
- `review_triage_report.md` — Markdown source
- Source data: `reviews_raw.json`, `human_sorting.json`, `ai_sorting.json`, `comparison.json`

---

## 📊 Live Demos

- **Quest 1 Site:** https://zprotons.github.io/analytics-demo-site/
- **Quest 1 Repo:** https://github.com/ZProtons/analytics-demo-site
- **Quest 4 Dashboard:** Open `quest4/dashboard_static.html` in browser

## 🏷 Tags

`google-analytics` `ga4` `web-analytics` `data-analysis` `traffic-analysis` `python` `pandas` `nexlever` `learning-portfolio`