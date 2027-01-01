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
└── Quest 2: Find Patterns in Traffic Data (100 XP)
    ├── traffic_anomalies.xlsx        # Full daily data + anomaly table + summary
    ├── traffic_anomalies_chart.png   # Visual timeline with anomalies highlighted
    ├── traffic_anomalies_analysis.pdf # Detailed analysis document
    ├── traffic_anomalies_analysis.md  # Source markdown
    └── (analysis based on Google Merchandise Store GA4 sample, Nov 2020–Jan 2021)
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

## 📊 Live Demo

- **Quest 1 Site:** https://zprotons.github.io/analytics-demo-site/
- **Quest 1 Repo:** https://github.com/ZProtons/analytics-demo-site

## 🏷 Tags

`google-analytics` `ga4` `web-analytics` `data-analysis` `traffic-analysis` `python` `pandas` `nexlever` `learning-portfolio`