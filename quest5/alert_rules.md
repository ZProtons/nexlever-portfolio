# Website & Social Channel Alert Rules

**Business:** Analytics Demo Site (https://zprotons.github.io/analytics-demo-site/)  
**Context:** Content/education site with GA4 tracking, GitHub Pages hosting, social presence on LinkedIn/Twitter  
**Quest:** Intermediate Quest 2 — Alert Rules (200 XP)  
**Date:** January 2025  

---

## Alert Rule 1: Traffic Drop Alert

### Trigger Definition
| Parameter | Value |
|---|---|
| **Metric** | GA4 Sessions (daily) |
| **Condition** | Current day sessions < 70% of 7-day rolling average |
| **Evaluation Window** | Daily at 06:00 UTC (covers previous full day) |
| **Minimum Baseline** | 7-day average ≥ 20 sessions/day (avoids noise on new/low-traffic sites) |
| **Severity** | ⚠️ Warning (single day) → 🔴 Critical (2+ consecutive days) |

### Implementation (GA4 + Looker Studio / BigQuery)
```sql
-- Daily scheduled query
WITH daily AS (
  SELECT 
    PARSE_DATE('%Y%m%d', event_date) AS date,
    COUNT(DISTINCT session_id) AS sessions
  FROM `project.analytics_XXXXXX.events_*`
  WHERE _TABLE_SUFFIX BETWEEN FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 8 DAY))
                        AND FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY))
  GROUP BY date
),
baseline AS (
  SELECT 
    date,
    sessions,
    AVG(sessions) OVER (ORDER BY date ROWS BETWEEN 6 PRECEDING AND 1 PRECEDING) AS avg_7d
  FROM daily
)
SELECT date, sessions, avg_7d, 
       ROUND(sessions / NULLIF(avg_7d, 0) * 100, 1) AS pct_of_avg
FROM baseline
WHERE date = DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY)
  AND avg_7d >= 20
  AND sessions < avg_7d * 0.7
```

### False Alarm Analysis

| Scenario | Likelihood | Why It Happens | Mitigation |
|---|---|---|---|
| **Weekend/weekday mismatch** | HIGH (weekly) | Comparing Saturday to Mon-Fri average | Use day-of-week baseline (compare this Saturday to last 4 Saturdays) |
| **Holiday/seasonal dip** | MEDIUM (monthly) | Thanksgiving, Christmas, New Year | Maintain holiday calendar; suppress alerts on known dates |
| **Tracking outage** | LOW (quarterly) | GA4 tag fails, consent banner blocks | Cross-check with server logs / UptimeRobot |
| **Campaign pause** | MEDIUM (as needed) | Paid ads turned off intentionally | Tag campaign periods in annotation layer |
| **Bot traffic spike in baseline** | LOW | Baseline inflated by spam bots | Filter known bots in GA4; use "Engaged Sessions" instead |

**Estimated False Positive Rate:** **~40% without day-of-week baseline** → **~10% with day-of-week + holiday calendar**

---

## Alert Rule 2: Site Performance Degradation

### Trigger Definition
| Parameter | Value |
|---|---|
| **Metric** | PageSpeed Insights: Mobile LCP (Lab) + Field LCP (CrUX) |
| **Condition** | Lab LCP > 3.0s **OR** Field LCP (75th pct) > 4.0s |
| **Evaluation Window** | Daily via PageSpeed API (mobile strategy) |
| **Secondary Check** | CLS > 0.15 **OR** INP > 500ms |
| **Severity** | ⚠️ Warning (lab only) → 🔴 Critical (field data confirms) |

### Implementation
```python
# Daily PageSpeed API check
def check_performance():
    lab = fetch_pagespeed(strategy="mobile")  # Lab data
    field = fetch_crux(domain="zprotons.github.io")  # Field data (75th pct)
    
    alerts = []
    if lab.metrics.lcp > 3.0:
        alerts.append(f"⚠️ Lab LCP: {lab.metrics.lcp:.1f}s (>3.0s)")
    if field.lcp_75 > 4.0:
        alerts.append(f"🔴 Field LCP (p75): {field.lcp_75:.1f}s (>4.0s)")
    if lab.metrics.cls > 0.15:
        alerts.append(f"⚠️ CLS: {lab.metrics.cls:.2f} (>0.15)")
    if lab.metrics.inp > 500:
        alerts.append(f"⚠️ INP: {lab.metrics.inp}ms (>500ms)")
    return alerts
```

### False Alarm Analysis

| Scenario | Likelihood | Why It Happens | Mitigation |
|---|---|---|---|
| **Lab variance (Lighthouse flakiness)** | HIGH (daily) | Lighthouse scores vary ±15-20% run-to-run | Require 2 consecutive failures; use median of 3 runs |
| **New content/page type** | MEDIUM (weekly) | New blog post with large hero image | Exclude new URLs (<7 days) from alert; track per-template |
| **Third-party script delay** | MEDIUM (as needed) | Ads, chat widget, analytics slow | Budget third-party impact; alert on *total* not individual |
| **CrUX data delay (28-day rolling)** | LOW | Field data lags; reflects old state | Prioritize lab data for immediate alerts; field for trends |
| **Mobile network variance** | LOW | Simulated throttling vs real users | Use consistent test profile; document baseline |

**Estimated False Positive Rate:** **~30% (single run)** → **~8% (2 consecutive + median-of-3)**

---

## Alert Rule 3: Uptime / Availability Incident

### Trigger Definition
| Parameter | Value |
|---|---|
| **Metric** | UptimeRobot: HTTP 200 OK + response time |
| **Condition** | **Down:** 2 consecutive failed checks from 2+ locations **OR** Response time > 10s |
| **Evaluation Window** | Real-time (5-min checks) |
| **Notification** | Immediate (email + Slack + SMS for critical) |
| **Severity** | 🔴 Critical (immediate) |

### Implementation (UptimeRobot Webhook → Slack/Email)
```json
// UptimeRobot alert contact: Webhook to your handler
{
  "monitorID": 123456789,
  "monitorFriendlyName": "Analytics Demo Site",
  "monitorURL": "https://zprotons.github.io/analytics-demo-site/",
  "alertType": 1,  // 1=down, 2=up, 99=paused
  "alertDateTime": "2025-01-15 14:32:10",
  "alertDetails": "HTTP timeout after 30s from US-East, EU-London",
  "monitorAlertContacts": ["email", "slack", "sms"]
}
```

### False Alarm Analysis

| Scenario | Likelihood | Why It Happens | Mitigation |
|---|---|---|---|
| **Single-location network blip** | MEDIUM (weekly) | One PoP has routing issue | Require 2+ locations (UptimeRobot default: 3 of 6) |
| **GitHub Pages deploy delay** | MEDIUM (per deploy) | 2-5 min propagation after push | Suppress alerts for 5 min after known deploy webhook |
| **CDN edge cache miss / cold start** | LOW (daily) | First request after cache expiry | Increase timeout to 30s; ignore single slow response |
| **DNS propagation (custom domain)** | LOW (rare) | DNS change not fully propagated | Use longer TTL; monitor DNS separately |
| **Rate limiting / WAF false positive** | LOW (monthly) | Security service blocks monitoring IPs | Whitelist UptimeRobot IPs (published list) |

**Estimated False Positive Rate:** **~5% (with 2-location requirement)** → **~1% (with deploy suppression)**

---

## Alert Rule 4: Negative Sentiment Spike (Social/Reviews)

### Trigger Definition
| Parameter | Value |
|---|---|
| **Metric** | Brand mentions sentiment (Twitter/X, LinkedIn, G2, Capterra, Reddit) |
| **Condition** | **1-star review appears** OR **Negative mentions > 3x daily average** OR **Single mention with >500 engagement + negative** |
| **Evaluation Window** | Every 4 hours (covers review platforms + social APIs) |
| **Sources** | G2, Capterra, TrustRadius (reviews); Twitter/X, LinkedIn, Reddit (social) |
| **Severity** | 🔴 Critical (1-star review) → ⚠️ Warning (volume spike) |

### Implementation (Hybrid: Review API + Social Listening)
```python
# Review platforms (check every 4h)
def check_reviews():
    alerts = []
    for platform in ["g2", "capterra"]:
        new_reviews = fetch_new_reviews(platform, since_hours=4)
        for r in new_reviews:
            if r.rating <= 2:  # 1 or 2 stars
                alerts.append(f"🔴 {platform}: {r.rating}-star review — \"{r.title}\"")
    
    # Social sentiment (Twitter/X, Reddit, LinkedIn)
    negative_mentions = fetch_negative_mentions(since_hours=4)
    baseline = get_daily_negative_baseline()  # 7-day avg
    if len(negative_mentions) > baseline * 3:
        alerts.append(f"⚠️ Negative mention spike: {len(negative_mentions)} vs {baseline} avg")
    
    # High-engagement negative
    for m in negative_mentions:
        if m.engagement > 500:
            alerts.append(f"🔴 Viral negative: {m.platform} ({m.engagement} engagement) — {m.text[:100]}")
    return alerts
```

### False Alarm Analysis

| Scenario | Likelihood | Why It Happens | Mitigation |
|---|---|---|---|
| **Competitor comparison post** | MEDIUM (weekly) | "X vs Y" posts mention brand negatively | Filter comparative language; require direct complaint |
| **Sarcasm / meme misclassification** | HIGH (daily) | "Notion is so fast 😭" (positive sarcasm flagged negative) | Use context-aware sentiment (LLM) not keyword-based |
| **Support ticket posted publicly** | MEDIUM (weekly) | User posts error screenshot asking for help | Tag as "support request" not "complaint"; route to support |
| **Coordinated brigade / spam** | LOW (monthly) | Mass negative reviews from bots | Detect duplicate IPs/text; require verified purchase |
| **Platform API delay/backfill** | LOW | Reviews appear in batch after delay | Deduplicate by review ID; track "first seen" timestamp |

**Estimated False Positive Rate:** **~50% (keyword sentiment)** → **~15% (LLM + support-tag filtering)**

---

## Alert Rule 5: Conversion / Goal Drop

### Trigger Definition
| Parameter | Value |
|---|---|
| **Metric** | GA4 Key Events (conversions): `sign_up`, `contact`, `file_download` |
| **Condition** | Daily conversions < 50% of 7-day rolling average **AND** sessions > 80% of baseline (traffic didn't drop) |
| **Evaluation Window** | Daily at 06:00 UTC |
| **Segmentation** | By source/medium (organic, direct, referral) |
| **Severity** | ⚠️ Warning (single channel) → 🔴 Critical (all channels) |

### Implementation
```sql
-- Detect conversion rate drop (not just volume)
WITH daily AS (
  SELECT 
    date,
    traffic_source,
    COUNT(DISTINCT session_id) AS sessions,
    COUNTIF(event_name IN ('sign_up','contact','file_download')) AS conversions
  FROM `project.analytics_XXXXXX.events_*`
  WHERE _TABLE_SUFFIX BETWEEN FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 8 DAY))
                        AND FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY))
  GROUP BY date, traffic_source
),
with_baseline AS (
  SELECT 
    date,
    traffic_source,
    sessions,
    conversions,
    SAFE_DIVIDE(conversions, sessions) AS cvr,
    AVG(SAFE_DIVIDE(conversions, sessions)) OVER (
      PARTITION BY traffic_source 
      ORDER BY date ROWS BETWEEN 6 PRECEDING AND 1 PRECEDING
    ) AS avg_cvr_7d,
    AVG(sessions) OVER (
      PARTITION BY traffic_source 
      ORDER BY date ROWS BETWEEN 6 PRECEDING AND 1 PRECEDING
    ) AS avg_sessions_7d
  FROM daily
)
SELECT date, traffic_source, sessions, conversions, cvr, avg_cvr_7d, avg_sessions_7d
FROM with_baseline
WHERE date = DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY)
  AND avg_sessions_7d >= 10
  AND sessions > avg_sessions_7d * 0.8
  AND cvr < avg_cvr_7d * 0.5
```

### False Alarm Analysis

| Scenario | Likelihood | Why It Happens | Mitigation |
|---|---|---|---|
| **Weekend vs weekday CVR difference** | HIGH (weekly) | B2B signups drop on weekends | Day-of-week baseline per channel |
| **Form/Tracking breakage** | LOW (quarterly) | GA4 event not firing (real issue, not false!) | This is a TRUE positive — investigate immediately |
| **Campaign landing page change** | MEDIUM (as needed) | New page has different conversion flow | Annotate changes; compare to pre-change baseline |
| **Bot/spam traffic inflates sessions** | MEDIUM (monthly) | Sessions up, conversions flat → CVR drops | Filter bots in GA4; use "Engaged Sessions" denominator |
| **Seasonal intent shift** | LOW (quarterly) | "Analytics tutorial" traffic converts less in Dec | Year-over-year comparison; seasonal baseline |

**Estimated False Positive Rate:** **~35% (naive)** → **~12% (day-of-week + bot filter + engaged sessions)**

---

## Summary: False Alarm Rates & Tuning

| Alert Rule | Raw False Positive Rate | Tuned Rate | Key Tuning Levers |
|---|---|---|---|
| 1. Traffic Drop | ~40% | ~10% | Day-of-week baseline, holiday calendar, engaged sessions |
| 2. Performance | ~30% | ~8% | Median-of-3 runs, 2 consecutive failures, per-template baselines |
| 3. Uptime | ~5% | ~1% | Multi-location (2+), deploy suppression, whitelist monitoring IPs |
| 4. Sentiment | ~50% | ~15% | LLM sentiment, support-request tagging, comparative filter |
| 5. Conversion Drop | ~35% | ~12% | Day-of-week CVR, bot filter, engaged sessions denominator |

---

## Recommended Alert Stack (Free Tier Friendly)

| Layer | Tool | Cost | Use For |
|---|---|---|---|
| **Collection** | GA4 + BigQuery (free tier) | Free* | Traffic, conversions, events |
| | UptimeRobot | Free (50 monitors) | Uptime, response time |
| | PageSpeed API | Free (25k/day) | Lab Core Web Vitals |
| | CrUX API | Free | Field Core Web Vitals |
| | Twitter/Reddit API | Free (basic) | Social mentions |
| | G2/Capterra RSS/Email | Free | Review monitoring |
| **Processing** | GitHub Actions / Cloudflare Workers | Free tier | Scheduled queries, API calls |
| **Alerting** | Slack Webhook / Email / Discord | Free | Notification delivery |
| **Visualization** | Looker Studio / Grafana | Free | Dashboards, historical context |

*BigQuery: 1 TB query/month free; GA4 export ~1-5 GB/day for small sites

---

## Escalation Policy

| Severity | Response Time | Channel | Owner |
|---|---|---|---|
| 🔴 Critical (downtime, 1-star review, all-channel CVR drop) | 15 min | SMS + Slack + Call | Dev/Marketing Lead |
| ⚠️ Warning (traffic dip, perf regression, sentiment spike) | 2 hours | Slack + Email | Analyst |
| ℹ️ Info (single-channel CVR dip, lab perf only) | Next business day | Slack | Analyst |

---

## Maintenance Checklist (Monthly)

- [ ] Review fired alerts → classify true/false positive
- [ ] Update holiday calendar for next month
- [ ] Adjust baselines if traffic grew >20%
- [ ] Verify UptimeRobot locations still optimal
- [ ] Check PageSpeed API quota usage
- [ ] Review sentiment classifier accuracy (sample 20 mentions)
- [ ] Update escalation contacts

---

*Document created for NexLever Intermediate Quest 2 — Alert Rules (200 XP)*  
*All rules designed for the Analytics Demo Site (https://zprotons.github.io/analytics-demo-site/)*  
*Adapt thresholds and sources for your specific business context*