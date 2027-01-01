# Website Monitoring Dashboard — Setup Guide

**Site:** https://zprotons.github.io/analytics-demo-site/  
**Quest:** Intermediate Quest 1 — Website Monitoring Dashboard (200 XP)

---

## Overview

This dashboard monitors three critical aspects of your website:

| Tool | What It Tracks | Free Tier |
|------|----------------|-----------|
| **UptimeRobot** | Uptime %, response time, downtime alerts | 50 monitors, 5-min intervals |
| **PageSpeed Insights** | Core Web Vitals, performance scores | Unlimited (API: 25k/day) |
| **Google Search Console** | Search traffic, clicks, impressions, position | Free (unlimited) |

---

## 1. UptimeRobot Setup (5 minutes)

### Create Account & Monitor
1. Go to **https://uptimerobot.com** → Sign up (free)
2. Click **"Add New Monitor"**
3. Configure:
   - **Monitor Type:** HTTP(s)
   - **Friendly Name:** `Analytics Demo Site`
   - **URL:** `https://zprotons.github.io/analytics-demo-site/`
   - **Monitoring Interval:** 5 minutes (free tier)
   - **Alert Contacts:** Add your email → enable "Down" alerts
4. Click **"Create Monitor"**

### Get API Key (for dashboard integration)
1. Go to **My Settings** → **API Settings**
2. **Main API Key** → Copy (read-only is fine for dashboard)
3. **Monitor-specific API Key** (optional): Click monitor → "API Key"

### API Endpoint for Dashboard
```
GET https://api.uptimerobot.com/v2/getMonitors
Headers: Content-Type: application/x-www-form-urlencoded
Body: api_key=YOUR_KEY&format=json&logs=1&response_times=1&response_times_limit=100
```

---

## 2. PageSpeed Insights Setup (2 minutes)

### Option A: Manual Checks (no setup)
Visit: **https://pagespeed.web.dev/** → Enter your URL → Run

### Option B: API for Automation (recommended)
1. Go to **Google Cloud Console** → **APIs & Services** → **Library**
2. Search **"PageSpeed Insights API"** → **Enable**
3. **Credentials** → **Create Credentials** → **API Key**
4. (Optional) Restrict key to PageSpeed Insights API only

### API Endpoint
```
GET https://www.googleapis.com/pagespeedonline/v5/runPagespeed
?url=https://zprotons.github.io/analytics-demo-site/
&key=YOUR_API_KEY
&strategy=mobile  (or desktop)
&category=performance&category=accessibility&category=best-practices&category=seo
```

### Core Web Vitals Thresholds (Google's "Good" ratings)
| Metric | Good | Needs Improvement | Poor |
|--------|------|-------------------|------|
| **LCP** (Largest Contentful Paint) | ≤ 2.5s | 2.5–4.0s | > 4.0s |
| **FID** (First Input Delay) | ≤ 100ms | 100–300ms | > 300ms |
| **CLS** (Cumulative Layout Shift) | ≤ 0.1 | 0.1–0.25 | > 0.25 |
| **INP** (Interaction to Next Paint) | ≤ 200ms | 200–500ms | > 500ms |

---

## 3. Google Search Console Setup (10 minutes)

### Verify Ownership
1. Go to **https://search.google.com/search-console**
2. **Add Property** → **URL Prefix** → Enter: `https://zprotons.github.io/analytics-demo-site/`
3. **Verification Methods:**
   - **HTML Tag** (easiest for GitHub Pages):
     - Copy the `<meta name="google-site-verification" content="...">` tag
     - Add to `index.html` `<head>` section
     - Push to GitHub → wait for deploy → click **Verify**
   - **DNS Record** (if custom domain): Add TXT record
   - **Google Analytics** (if already linked): Auto-verify

### Submit Sitemap
1. In GSC: **Sitemaps** → Add `sitemap.xml` (create one if needed)
2. For GitHub Pages: Create `sitemap.xml` in repo root:
```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://zprotons.github.io/analytics-demo-site/</loc></url>
  <url><loc>https://zprotons.github.io/analytics-demo-site/GA4-METRICS-GUIDE.md</loc></url>
</urlset>
```

### Key Reports to Monitor
- **Performance** → Search results (clicks, impressions, CTR, position)
- **Indexing** → Pages (indexed vs not indexed)
- **Experience** → Core Web Vitals (field data)
- **Enhancements** → Mobile usability, breadcrumbs, etc.

---

## 4. Dashboard Integration Options

### Option 1: Static Dashboard (Current — No API Keys Needed)
- Uses simulated but realistic data
- Perfect for portfolio/demo
- **Files:** `dashboard.html`, `dashboard_static.html`, `monitoring_dashboard.pdf`

### Option 2: Client-Side JavaScript (API Keys Exposed)
```javascript
// UptimeRobot
fetch('https://api.uptimerobot.com/v2/getMonitors', {
  method: 'POST',
  headers: {'Content-Type': 'application/x-www-form-urlencoded'},
  body: 'api_key=YOUR_KEY&format=json&logs=1'
})
```
⚠️ **Warning:** API keys visible in browser. Use read-only keys.

### Option 3: Serverless Functions (Recommended for Production)
Deploy a small backend (Netlify Functions, Vercel, Cloudflare Workers):

```javascript
// netlify/functions/uptime.js
export async function handler() {
  const res = await fetch('https://api.uptimerobot.com/v2/getMonitors', {
    method: 'POST',
    headers: {'Content-Type': 'application/x-www-form-urlencoded'},
    body: `api_key=${process.env.UPTIMEROBOT_KEY}&format=json&logs=1`
  });
  return { statusCode: 200, body: await res.text() };
}
```
Then call `/.netlify/functions/uptime` from dashboard.

### Option 4: Scheduled Data Collection (Best for History)
- GitHub Actions / Cron job → fetch APIs daily → store in JSON/CSV → dashboard reads local files
- No API keys in frontend
- Builds historical trends automatically

---

## 5. Alerting Configuration

### UptimeRobot Alerts (Built-in)
- **Down alerts:** Email, SMS, Slack, Webhook, PagerDuty, Telegram
- **Keyword monitoring:** Check for specific text on page
- **SSL certificate expiry:** 30/14/7/3/1 day warnings

### Custom Alerts (via Dashboard)
Add to your dashboard JavaScript:
```javascript
function checkAlerts(data) {
  const alerts = [];
  if (data.uptime < 99.9) alerts.push('⚠️ Uptime below 99.9%');
  if (data.mobile_perf < 70) alerts.push('🐌 Mobile performance degraded');
  if (data.avg_position > 20) alerts.push('📉 Search ranking dropped');
  // Send to Slack/Discord webhook
  if (alerts.length) sendWebhook(alerts);
}
```

---

## 6. Files in This Quest

| File | Description |
|------|-------------|
| `dashboard.html` | Live dashboard (fetches `dashboard_data.json`) |
| `dashboard_static.html` | Standalone version (data inlined) — for screenshots/PDF |
| `dashboard_data.json` | Simulated monitoring data (90 days uptime, 30 days PSI, 90 days GSC) |
| `monitoring_dashboard.pdf` | PDF export of dashboard |
| `MONITORING_SETUP_GUIDE.md` | This file |
| `monitoring_data.json` | Raw generated data (25k+ uptime checks, 30 PSI records, 810 GSC records) |

---

## 7. Screenshots for Submission

The dashboard includes:
- ✅ **Uptime card** with 90-day %, 7-day %, avg response, incident count
- ✅ **Uptime trend chart** (last 30 days + 90-day overview)
- ✅ **PageSpeed card** with mobile/desktop scores + LCP
- ✅ **PageSpeed trend chart** (30 days)
- ✅ **Search Console card** with clicks, impressions, CTR, position
- ✅ **GSC trend chart** (14 days)
- ✅ **Incidents table** with dates, durations, locations
- ✅ **Top search queries** with clicks/impressions
- ✅ **Device breakdown** (mobile/desktop/tablet)
- ✅ **Top countries** by clicks

---

## 8. Next Steps (To Make It Real)

1. **Sign up for UptimeRobot** → add monitor → get API key
2. **Enable PageSpeed Insights API** in Google Cloud → get API key
3. **Verify site in Google Search Console** (HTML tag method)
4. **Choose integration approach:**
   - Quick demo: Use static dashboard as-is
   - Portfolio: Build Netlify Functions to proxy APIs
   - Production: Set up GitHub Action to collect daily → commit data → auto-deploy dashboard
5. **Customize alerts** for your thresholds
6. **Add to portfolio** with live link + screenshots

---

*Generated for NexLever Intermediate Quest 1 — Website Monitoring Dashboard*
*Data simulated for demonstration; replace with real API connections for production use.*