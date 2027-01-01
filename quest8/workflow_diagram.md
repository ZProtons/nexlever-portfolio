# AI Monitoring Assistant — Workflow Diagram

```mermaid
flowchart TD
    %% Stage 1: Collection
    subgraph COLLECT["🔄 STAGE 1: Data Collection (Scheduled)"]
        GA4[("GA4 Collector\nGA4 Data API v1\nDaily 06:00 UTC")]
        REV[("Reviews Collector\nG2, Capterra, TrustRadius\nApp Store, Play Store\nEvery 4 hours")]
        SOC[("Social Collector\nTwitter API v2, Reddit, LinkedIn\nEvery 15 minutes")]
    end

    %% Stage 2: Normalization
    subgraph NORM["🔧 STAGE 2: Normalization & Enrichment"]
        RAW["Raw JSON\nfrom collectors"]
        SCHEMA["Schema Unification\nCommon: date, metric, value, metadata"]
        ANOM["Anomaly Detection\nz-score, % vs 7d avg"]
        ENRICH["Enrichment\nSentiment (VADER/BERT)\nTopic extraction (KeyBERT)\nEntity recognition"]
    end

    %% Stage 3: AI Analysis
    subgraph AI["🤖 STAGE 3: AI Analysis Engine"]
        TRAF["Traffic Analyzer\n• Trend detection\n• Source/device decomposition\n• Funnel drop-off ID"]
        REVA["Review Analyzer\n• Sentiment aggregation\n• Topic clustering\n• Critical flagging"]
        SOCA["Social Analyzer\n• Volume trends\n• Viral detection\n• Negative theme clustering\n• Enterprise risk"]
        ALERT["Alert Engine\n• Traffic drop >30%\n• CR drop >30%\n• Critical reviews\n• Viral negative mentions\n• Enterprise complaints"]
        INSIGHT["Insight Synthesis\nCross-signal correlation\nTraffic drop + negative social = site issue"]
    end

    %% Stage 4: Action Generation
    subgraph ACT["🎯 STAGE 4: Action Generation"]
        RULE_ACT["Rule-Based Actions\nDeterministic: alert → template\nP0-P3 priority"]
        LLM_ACT["LLM Actions (GPT-4o-mini)\nContext-aware nuanced actions\nDraft responses\nTemperature: 0.2"]
        DEDUP["Deduplication & Ranking\nMerge similar, suppress noise\nRank: impact × urgency"]
    end

    %% Stage 5: Report & Delivery
    subgraph REPORT["📊 STAGE 5: Report Generation & Delivery"]
        HTML["HTML Report\nTailwind CSS responsive\nKPIs, insights, alerts, actions"]
        PDF["PDF Export\nWeasyPrint\nPrint-optimized"]
        XLSX["Excel Export\n8 sheets: Summary, Traffic, Reviews,\nSocial, Alerts, Actions, Workflow, Guide"]
        NOTIF["Notifications\nSlack webhook / Email / Teams\nSummary + link to report"]
        DASH["Live Dashboard\nGitHub Pages / Cloud Run / Vercel"]
    end

    %% Stage 6: Human Review
    subgraph HUMAN["👤 STAGE 6: Human-in-the-Loop"]
        UI["Review UI\nReact: Approve / Defer / Dismiss"]
        SYNC["Sync to Tools\nLinear / Jira / Asana API"]
        AUDIT["Audit Log\nBigQuery: decision per action"]
    end

    %% Stage 7: Learning Loop
    subgraph LEARN["🔁 STAGE 7: Continuous Learning"]
        FEEDBACK["Feedback Capture\nHuman decisions logged"]
        RETRAIN["Model Retraining\nWeekly fine-tune on accept/reject"]
        TUNE["Rule Tuning\nMonthly threshold adjustment\nFP/FN rates"]
        QUALITY["Signal Quality\nCollector uptime, freshness, drift"]
    end

    %% Connections
    GA4 --> RAW
    REV --> RAW
    SOC --> RAW
    RAW --> SCHEMA
    SCHEMA --> ANOM
    ANOM --> ENRICH
    ENRICH --> TRAF
    ENRICH --> REVA
    ENRICH --> SOCA
    ENRICH --> ALERT
    TRAF --> INSIGHT
    REVA --> INSIGHT
    SOCA --> INSIGHT
    ALERT --> INSIGHT
    INSIGHT --> RULE_ACT
    INSIGHT --> LLM_ACT
    RULE_ACT --> DEDUP
    LLM_ACT --> DEDUP
    DEDUP --> HTML
    DEDUP --> PDF
    DEDUP --> XLSX
    DEDUP --> NOTIF
    HTML --> DASH
    NOTIF --> UI
    UI --> SYNC
    UI --> AUDIT
    AUDIT --> FEEDBACK
    FEEDBACK --> RETRAIN
    FEEDBACK --> TUNE
    FEEDBACK --> QUALITY
    RETRAIN -.-> LLM_ACT
    TUNE -.-> ALERT
    QUALITY -.-> RAW

    %% Styling
    classDef collect fill:#1e3a5f,stroke:#3b82f6,color:#fff
    classDef norm fill:#1e4d3a,stroke:#22c55e,color:#fff
    classDef ai fill:#4c1d95,stroke:#a855f7,color:#fff
    classDef act fill:#7c2d12,stroke:#f97316,color:#fff
    classDef report fill:#1e1e1e,stroke:#64748b,color:#fff
    classDef human fill:#450a0a,stroke:#ef4444,color:#fff
    classDef learn fill:#0c2d1a,stroke:#22c55e,color:#fff

    class GA4,REV,SOC collect
    class RAW,SCHEMA,ANOM,ENRICH norm
    class TRAF,REVA,SOCA,ALERT,INSIGHT ai
    class RULE_ACT,LLM_ACT,DEDUP act
    class HTML,PDF,XLSX,NOTIF,DASH report
    class UI,SYNC,AUDIT human
    class FEEDBACK,RETRAIN,TUNE,QUALITY learn
```

## Data Flow Summary

| Stage | Component | Technology | Frequency | Output |
|-------|-----------|------------|-----------|--------|
| 1 | GA4 Collector | GA4 Data API v1 | Daily 06:00 UTC | Sessions, conversions, revenue by source/device |
| 1 | Reviews Collector | RSS/API scraping | Every 4 hours | New reviews with sentiment, topics |
| 1 | Social Collector | Twitter/Reddit/LinkedIn API | Every 15 min | Mentions with engagement, sentiment |
| 2 | Normalization | Apache Beam / dbt | Continuous | Unified schema in BigQuery/Snowflake |
| 2 | Anomaly Detection | Statistical thresholds | Per batch | Flagged outliers |
| 2 | Enrichment | VADER + KeyBERT | Per record | Sentiment, topics, entities |
| 3 | Traffic Analyzer | Python (pandas) | Daily | Trends, decomposition, funnel gaps |
| 3 | Review Analyzer | Python (pandas) | Daily | Sentiment stats, critical flags |
| 3 | Social Analyzer | Python (pandas) | Daily | Volume, viral, themes, enterprise risk |
| 3 | Alert Engine | Rule engine (Quest 5) | Daily | Triggered alerts with severity |
| 3 | Insight Synthesis | Cross-correlation logic | Daily | Combined insights |
| 4 | Rule Actions | Deterministic mapping | Per alert | P0-P3 action templates |
| 4 | LLM Actions | GPT-4o-mini (JSON mode) | Daily | Nuanced actions, draft responses |
| 4 | Deduplication | Custom logic | Daily | Ranked unique action list |
| 5 | HTML Report | Jinja2 + Tailwind | Daily | Interactive dashboard |
| 5 | PDF Export | WeasyPrint | Daily | Print-ready report |
| 5 | Excel Export | openpyxl | Daily | 8-sheet workbook |
| 5 | Notifications | Slack/Email webhooks | Daily | Summary + deep link |
| 6 | Review UI | React + API | On-demand | Approve/Defer/Dismiss |
| 6 | Tool Sync | Linear/Jira/Asana API | On approve | Issue creation |
| 7 | Learning Loop | Weekly/Monthly batch | Scheduled | Improved models, tuned rules |

## Key Design Decisions

1. **Deterministic + LLM Hybrid**: Rule-based actions for reliability (P0 alerts), LLM for nuance (draft responses, edge cases)
2. **Structured LLM Output**: JSON schema enforcement via `response_format` — no parsing fragile text
3. **Human-in-the-Loop Required**: No auto-execution; every action requires human approval
4. **Audit Everything**: Every decision logged for retraining and compliance
5. **Cost Control**: GPT-4o-mini (~$0.15/1M tokens), batch processing, caching
6. **Observability**: End-to-end latency < 30 min, collector health dashboards, AI quality metrics
