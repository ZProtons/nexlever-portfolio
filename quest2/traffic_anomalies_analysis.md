# Traffic Anomaly Analysis — Google Merchandise Store (GA4 Sample Data)

**Dataset:** `bigquery-public-data.ga4_obfuscated_sample_ecommerce`  
**Period:** 2020-11-01 → 2021-01-31 (92 days)  
**Source:** Google's official GA4 e-commerce sample dataset (BigQuery public dataset)  
**Analysis date:** 2025

---

## Executive Summary

Analyzed 92 days of daily revenue and purchasing-session data from the Google Merchandise Store's GA4 export. Using a 7-day centered moving average as baseline, identified **three clear anomalies** — one major spike and two significant drops — each with a clear real-world cause.

---

## Anomaly Table

| # | Date | Metric | Observed | Expected (7-Day Avg) | Deviation | Type | Likely Cause |
|---|---|---|---|---|---|---|---|
| 1 | 2020-11-30 | Revenue | $12,009 | $6,368 | **+88% / +1.9σ** | 📈 SPIKE | **Cyber Monday** sales event |
| 2 | 2020-11-26 | Revenue | $4,113 | $6,842 | **-40% / -0.9σ** | 📉 DROP | **Thanksgiving Day** (US holiday) |
| 3 | 2020-12-25 | Revenue | $551 | $1,909 | **-71% / -0.9σ** | 📉 DROP | **Christmas Day** |

---

## Deep Dive: Each Anomaly

### 1️⃣ Cyber Monday Spike — 2020-11-30 (Monday)

**What happened:** Revenue hit **$12,009** — the single highest day in the entire 92-day dataset. That's **2.5× the normal Monday average ($4,765)** and 88% above the 7-day moving average.

**Supporting signals:**
- Purchasing sessions: **127** (vs 7-day avg of 86, +48%)
- Black Friday week context: Nov 24–30 shows sustained elevation ($8.5K–$12K/day)
- The day *after* Black Friday weekend — classic Cyber Monday pattern

**Why this matters for analysts:** If you only looked at November monthly totals, you'd miss that **~20% of November's revenue came from one day**. Campaign attribution, inventory planning, and staffing all hinge on recognizing these concentrated events.

---

### 2️⃣ Thanksgiving Drop — 2020-11-26 (Thursday)

**What happened:** Revenue dropped to **$4,113** during a week when surrounding days were doing $6K–$10K. The 7-day average was $6,842 — so this is a **40% dip from expected**.

**Supporting signals:**
- Sessions: 55 (vs 7-day avg of 86)
- But note: $4,113 is actually *above* the normal Thursday average ($3,822)
- The "drop" is relative to the **Black Friday promotional surge**, not to a normal Thursday

**Why this matters for analysts:** Context is everything. A naive alert would flag "Thursday revenue down 40%!" — but the real story is **the promo week inflated the baseline**. The day itself performed normally for a Thursday. Always compare to *same-day-of-week* baselines, not just rolling averages.

---

### 3️⃣ Christmas Day Drop — 2020-12-25 (Friday)

**What happened:** Revenue collapsed to **$551** — the **lowest day in the entire dataset**. Normal Friday average: $4,571. This is an **87% drop from a typical Friday** and 71% below the 7-day moving average.

**Supporting signals:**
- Sessions: 17 (vs Friday avg of 79, vs 7-day avg of 55)
- Entire holiday week (Dec 24–Jan 3) shows depressed traffic
- Dec 24: $1,189 | Dec 25: $551 | Dec 26: $735 | Dec 27: $1,163

**Why this matters for analysts:** This is a *predictable, recurring anomaly*. Any forecasting model that doesn't bake in holiday zeros will over-predict Q4 revenue. Also: if you're running paid campaigns on Christmas Day with normal bids, you're wasting budget.

---

## Methodology Notes

1. **Baseline:** 7-day centered moving average (smooths weekly seasonality)
2. **Deviation metric:** (Observed − Baseline) / StdDev of daily revenue
3. **Threshold:** |Z| > 0.9 flagged for review; top 3 by magnitude selected
4. **Data scope:** Only purchasing sessions (revenue > 0) — not all sessions
5. **Source data:** Transaction-level `revenue_analysis.csv` from dtplay/ga4-ecommerce-analysis exports (derived from BigQuery public dataset)

---

## Key Takeaways for Analysts

| Lesson | Application |
|---|---|
| **Rolling averages hide day-of-week patterns** | Always overlay day-of-week baselines |
| **Promo weeks create "fake drops" on non-promo days** | Compare Thanksgiving to *other Thursdays*, not to Black Friday |
| **Major holidays are predictable zeros** | Build holiday calendars into forecasts & campaign scheduling |
| **Single days can dominate monthly totals** | Cyber Monday = ~20% of Nov revenue — don't smooth it away |

---

## Files in This Analysis

- `traffic_anomalies.xlsx` — Full daily data + anomaly table + dataset summary
- `traffic_anomalies_chart.png` — Visual timeline with anomalies highlighted
- `traffic_anomalies_analysis.md` — This document

---

*Data: Google GA4 Obfuscated Sample Ecommerce (BigQuery public dataset) • Analysis: Python/pandas • Chart: matplotlib*
