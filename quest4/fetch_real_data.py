#!/usr/bin/env python3
"""
Real Data Fetcher for Website Monitoring Dashboard

This script fetches live data from:
- UptimeRobot API
- PageSpeed Insights API  
- Google Search Console API (requires OAuth)

Run periodically (e.g., daily via GitHub Actions) to build historical data.
"""

import os
import json
import requests
from datetime import datetime, timedelta
from pathlib import Path

# ============================================================
# CONFIGURATION — Set these as environment variables
# ============================================================
UPTIMEROBOT_API_KEY = os.getenv("UPTIMEROBOT_API_KEY")  # Read-only key
PAGESPEED_API_KEY = os.getenv("PAGESPEED_API_KEY")
GSC_CREDENTIALS_FILE = os.getenv("GSC_CREDENTIALS_FILE")  # Service account JSON
SITE_URL = "https://zprotons.github.io/analytics-demo-site/"

DATA_DIR = Path(__file__).parent / "historical_data"
DATA_DIR.mkdir(exist_ok=True)

# ============================================================
# UPTIMEROBOT
# ============================================================
def fetch_uptimerobot():
    if not UPTIMEROBOT_API_KEY:
        print("⚠️  UPTIMEROBOT_API_KEY not set")
        return None

    url = "https://api.uptimerobot.com/v2/getMonitors"
    payload = {
        "api_key": UPTIMEROBOT_API_KEY,
        "format": "json",
        "logs": 1,
        "response_times": 1,
        "response_times_limit": 100,
        "custom_uptime_ratios": "1-7-30-90"
    }

    try:
        r = requests.post(url, data=payload, timeout=30)
        r.raise_for_status()
        data = r.json()

        if data["stat"] != "ok":
            print(f"UptimeRobot error: {data.get('message')}")
            return None

        monitors = data.get("monitors", [])
        if not monitors:
            print("No monitors found")
            return None

        monitor = monitors[0]  # First monitor
        return {
            "fetched_at": datetime.now().isoformat(),
            "monitor_id": monitor["id"],
            "name": monitor["friendly_name"],
            "url": monitor["url"],
            "status": monitor["status"],  # 0=paused, 1=not checked, 2=up, 8=seems down, 9=down
            "uptime_ratios": monitor.get("custom_uptime_ratio", ""),
            "avg_response_time": monitor.get("average_response_time"),
            "logs": monitor.get("logs", []),
            "response_times": monitor.get("response_times", [])
        }
    except Exception as e:
        print(f"UptimeRobot fetch failed: {e}")
        return None

# ============================================================
# PAGESPEED INSIGHTS
# ============================================================
def fetch_pagespeed(strategy="mobile"):
    if not PAGESPEED_API_KEY:
        print("⚠️  PAGESPEED_API_KEY not set")
        return None

    url = "https://www.googleapis.com/pagespeedonline/v5/runPagespeed"
    params = {
        "url": SITE_URL,
        "key": PAGESPEED_API_KEY,
        "strategy": strategy,
        "category": ["performance", "accessibility", "best-practices", "seo"]
    }

    try:
        r = requests.get(url, params=params, timeout=60)
        r.raise_for_status()
        data = r.json()

        lighthouse = data.get("lighthouseResult", {})
        categories = lighthouse.get("categories", {})
        audits = lighthouse.get("audits", {})

        return {
            "fetched_at": datetime.now().isoformat(),
            "strategy": strategy,
            "url": data.get("id", "").split("?")[0],
            "performance_score": round(categories.get("performance", {}).get("score", 0) * 100),
            "accessibility_score": round(categories.get("accessibility", {}).get("score", 0) * 100),
            "best_practices_score": round(categories.get("best-practices", {}).get("score", 0) * 100),
            "seo_score": round(categories.get("seo", {}).get("score", 0) * 100),
            "metrics": {
                "lcp": audits.get("largest-contentful-paint", {}).get("numericValue", 0) / 1000,
                "fid": audits.get("max-potential-fid", {}).get("numericValue", 0),
                "cls": audits.get("cumulative-layout-shift", {}).get("numericValue", 0),
                "inp": audits.get("interaction-to-next-paint", {}).get("numericValue", 0),
                "ttfb": audits.get("server-response-time", {}).get("numericValue", 0),
                "fcp": audits.get("first-contentful-paint", {}).get("numericValue", 0) / 1000
            }
        }
    except Exception as e:
        print(f"PageSpeed ({strategy}) fetch failed: {e}")
        return None

def fetch_all_pagespeed():
    return {
        "mobile": fetch_pagespeed("mobile"),
        "desktop": fetch_pagespeed("desktop")
    }

# ============================================================
# GOOGLE SEARCH CONSOLE (requires google-api-python-client)
# ============================================================
def fetch_search_console():
    """
    Requires:
    pip install google-api-python-client google-auth
    Service account with access to Search Console property
    """
    if not GSC_CREDENTIALS_FILE or not Path(GSC_CREDENTIALS_FILE).exists():
        print("⚠️  GSC_CREDENTIALS_FILE not set or not found")
        return None

    try:
        from google.oauth2 import service_account
        from googleapiclient.discovery import build

        SCOPES = ['https://www.googleapis.com/auth/webmasters.readonly']
        credentials = service_account.Credentials.from_service_account_file(
            GSC_CREDENTIALS_FILE, scopes=SCOPES
        )
        service = build('searchconsole', 'v1', credentials=credentials)

        # Last 30 days
        end_date = datetime.now().date()
        start_date = end_date - timedelta(days=30)

        request = {
            "startDate": start_date.isoformat(),
            "endDate": end_date.isoformat(),
            "dimensions": ["query", "page", "country", "device"],
            "rowLimit": 1000
        }

        response = service.searchanalytics().query(siteUrl=SITE_URL, body=request).execute()
        rows = response.get("rows", [])

        return {
            "fetched_at": datetime.now().isoformat(),
            "date_range": f"{start_date} to {end_date}",
            "total_clicks": sum(r["clicks"] for r in rows),
            "total_impressions": sum(r["impressions"] for r in rows),
            "rows": rows
        }
    except ImportError:
        print("⚠️  google-api-python-client not installed")
        return None
    except Exception as e:
        print(f"Search Console fetch failed: {e}")
        return None

# ============================================================
# MAIN — Fetch All & Save
# ============================================================
def main():
    print(f"🔄 Fetching monitoring data for {SITE_URL}")
    print(f"📁 Saving to {DATA_DIR}")

    results = {
        "site_url": SITE_URL,
        "fetched_at": datetime.now().isoformat(),
        "uptimerobot": fetch_uptimerobot(),
        "pagespeed": fetch_all_pagespeed(),
        "search_console": fetch_search_console()
    }

    # Save timestamped file
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    outfile = DATA_DIR / f"monitoring_{timestamp}.json"
    with open(outfile, "w") as f:
        json.dump(results, f, indent=2)

    # Also update latest.json for dashboard
    latest = DATA_DIR / "latest.json"
    with open(latest, "w") as f:
        json.dump(results, f, indent=2)

    print(f"✅ Saved to {outfile}")
    print(f"✅ Updated {latest}")

    # Print summary
    if results["uptimerobot"]:
        ur = results["uptimerobot"]
        print(f"  UptimeRobot: Status={ur['status']}, Avg Response={ur.get('avg_response_time')}ms")
    if results["pagespeed"]["mobile"]:
        ps = results["pagespeed"]["mobile"]
        print(f"  PageSpeed Mobile: Perf={ps['performance_score']}, LCP={ps['metrics']['lcp']:.1f}s")
    if results["pagespeed"]["desktop"]:
        ps = results["pagespeed"]["desktop"]
        print(f"  PageSpeed Desktop: Perf={ps['performance_score']}, LCP={ps['metrics']['lcp']:.1f}s")
    if results["search_console"]:
        gsc = results["search_console"]
        print(f"  Search Console: {gsc['total_clicks']} clicks, {gsc['total_impressions']} impressions")

if __name__ == "__main__":
    main()