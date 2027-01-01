# Google Analytics (GA4) — Key Metrics Guide

> A beginner-friendly guide to every important metric in Google Analytics 4,
> written for the **Analytics Demo Site** (`https://zprotons.github.io/analytics-demo-site/`).

---

## Quick GA4 Cheat Sheet

| Metric | Where to find it | What it answers |
|---|---|---|
| Active Users | Reports → Realtime / Audience | How many people are here? |
| Sessions | Reports → Acquisition / Engagement | How many visits happened? |
| Page Views | Reports → Engagement → Pages | What was looked at? |
| Events | Reports → Engagement → Events | What did people do? |
| Conversions | Reports → Engagement → Conversions | What goals were achieved? |
| Engagement Rate | Reports → Engagement | Is the content holding attention? |
| Bounce Rate (GA4) | Reports → Engagement | How many left without engaging? |
| Traffic Source | Reports → Acquisition | Where did visitors come from? |
| Avg. Engagement Time | Reports → Engagement | How long did people stay? |

---

## 1. Active Users

**What it is:** The number of unique people who visited your site in a given period. GA4 counts a user by a device/browser ID (the "client ID") stored in a cookie, so one person on two devices = two users.

**Why it matters:** This is your audience size — the most fundamental "how big is this?" number. Everything else (conversions, revenue, engagement) is meaningful in proportion to it.

**Good to know:**
- "New Users" counts people in their first session; "Returning Users" counts everyone else.
- Deleting cookies or using private browsing inflates the number.
- GA4's "Total Users" can exceed "Active Users" — Active Users only counts visitors during the time window.

**A healthy signal:** Growing month over month, with a reasonable returning-user share (100% new may mean you have reach but no retention).

---

## 2. Sessions

**What it is:** A *session* is one visit: a user lands on your site, browses, and leaves. GA4 starts a new session after 30 minutes of inactivity or at midnight.

**Why it matters:** Sessions ≈ visits. One user can have many sessions (today, tomorrow, next week). Sessions are the denominator for engagement rate and conversions per visit.

**Good to know:**
- Active Users ≤ Sessions ≤ Events (one user can make several sessions; one session contains many events).
- If Sessions ÷ Users is high (say 3+), you have loyal repeat visitors.

**A healthy signal:** Sessions per user between 1.2 and 2.0 for a content site; much higher can mean short, repeat visits (or tracking glitches).

---

## 3. Page Views (and Views per Session)

**What it is:** The total number of pages (or screens) loaded. Views per session = Page Views ÷ Sessions, i.e. how many pages an average visit covers.

**Why it matters:** Shows how deeply people explore. 1.0 views/session means everyone hits one page and leaves; 3–5 means they're browsing around.

**Good to know:**
- A refresh counts as another view.
- Compare views per *page* to find your most (and least) interesting content.

**A healthy signal:** 1.5–3 views per session for a small site. Below 1.2 suggests your landing page isn't leading people anywhere.

---

## 4. Events

**What it is:** Every interaction GA4 records — page views, scrolls, clicks, video plays, file downloads, and any *custom* events you define. On the demo site, clicking the three buttons fires the custom events `file_download`, `sign_up`, and `contact`.

**Why it matters:** Events are the raw material of GA4. Unlike older versions, GA4 has no separate "goals" — conversions are just events you mark as important.

**Good to know:**
- GA4 collects *automatically collected events* (first_visit, session_start, page_view, scroll, click) for free.
- *Enhanced measurement* (toggle in Admin → Data Streams) adds outbound clicks, site search, video engagement, file downloads.
- Custom events need code (like the `gtag('event', ...)` calls on the demo site) and can take up to 24h to appear in standard reports.

**A healthy signal:** You see at least your automatic events flowing in Realtime within minutes of opening the site.

---

## 5. Conversions

**What it is:** An event you have explicitly marked as a *key event* (formerly "conversion") — e.g., `sign_up`, `purchase`, or a demo button click. GA4 reports conversions per user, per session, and per traffic source.

**Why it matters:** This is the number that justifies the site existing. If the site's goal is signups, signups per session is the single most important metric.

**Good to know:**
- Mark an event as a key event in Admin → Events → toggle "Mark as key event."
- Conversions are attributed to the traffic source that brought the visitor — this reveals which channels actually produce results, not just traffic.

**A healthy signal:** Varies wildly by site type. For a demo, even 1 conversion proves the tracking pipeline works end-to-end.

---

## 6. Engagement Rate

**What it is:** The share of sessions that were "engaged" — meaning the session lasted 10+ seconds, or had a conversion, or had 2+ page views. GA4's replacement for the old Bounce Rate.

**Why it matters:** Separates real visits from accidental bounces (someone who landed and left instantly). A high engagement rate means traffic is relevant.

**Good to know:**
- Engagement Rate + Bounce Rate = 100% in GA4 (unlike Universal Analytics, where bounce rate was single-page sessions).
- Direct traffic from yourself (opening your own site) will keep this artificially high — filter yourself out when reading reports.

**A healthy signal:** 60–80% for a focused site. Below 50% usually means the traffic source doesn't match the content.

---

## 7. Bounce Rate (GA4 definition)

**What it is:** The share of sessions that were *not* engaged — the visitor left within 10 seconds without viewing a second page or converting.

**Why it matters:** High bounce on a landing page usually means the page didn't match what the visitor expected (bad ad targeting, misleading link text, slow load).

**Good to know:**
- A single-page blog post read for 9 seconds then abandoned counts as a bounce, even if it was actually read — the metric is imperfect for one-page content.
- Compare bounce rate *per traffic source*: a 40% bounce from organic search is fine; 90% from a paid ad is a problem.

**A healthy signal:** Under 40% is strong; 40–60% is normal for content sites; 70%+ needs investigation.

---

## 8. Traffic Source / Acquisition

**What it is:** Where visitors came from, grouped into channels:
- **Organic Search** — found you via Google/Bing
- **Direct** — typed the URL or came from a bookmark
- **Referral** — clicked a link from another site
- **Social** — from Twitter/X, Facebook, LinkedIn, etc.
- **Paid Search / Paid Social** — from ads

**Why it matters:** Tells you what's actually working. 1,000 visitors from a useless channel beats 10 visitors from a channel that converts.

**Good to know:**
- Always read traffic sources *together with* engagement rate and conversions — volume alone lies.
- "Direct" often hides mis-tagged links (missing UTM parameters). Use UTM tags (`?utm_source=...&utm_medium=...`) on links you share to get accurate attribution.

**A healthy signal:** A mix of channels. 90%+ direct usually means only you and your friends visit; 90%+ one source means you're dependent on that channel.

---

## 9. Average Engagement Time

**What it is:** The average time a user's browser tab was actually *in focus* on your site (GA4 pauses the clock when the tab is hidden). Replaces the old, misleading "Average Session Duration."

**Why it matters:** Real attention. 2 minutes of engaged reading beats 5 minutes of an open-but-ignored tab.

**Good to know:**
- Compare engagement time per page: your best content should have the highest times.
- Engagement time per session under 30 seconds usually means visitors aren't really reading.

**A healthy signal:** 1–3 minutes for a content page; longer for guides and documentation.

---

## 10. Demographics & Tech

**What it is:** Who your visitors are and what they use — country/city, language, device category (desktop/mobile/tablet), browser, OS, screen resolution.

**Why it matters:** Practical decisions come from here:
- 70% mobile traffic → test the site on a phone first
- Mostly one country → match the language and timezone of your content
- Old browsers in the list → check compatibility

**Good to know:**
- GA4 no longer reports age/gender by default (privacy changes) — location and device are the main demographic dimensions now.
- Data is sampled and estimated, especially at low volumes.

---

## Realtime Report — Your First Stop

**Reports → Realtime** shows the last 30 minutes of activity. When you're setting up:

1. Open the demo site in another tab.
2. Open **Reports → Realtime** in GA4.
3. You should see yourself appear within 60 seconds as 1 active user, 1 session, and page_view events.
4. Click the demo buttons — the `file_download`, `sign_up`, `contact` events appear in the event cards.

If you see yourself in Realtime, your analytics setup **works**. Everything else in GA4 is the same data with a 24-hour delay (standard reports) or 24 hours–48 hours for large properties.

---

## How to Read a GA4 Report (5-step habit)

1. **Who came?** — Active Users, New vs Returning
2. **From where?** — Traffic sources / channels
3. **What did they do?** — Events, page views, engagement time
4. **Did they matter?** — Conversions (key events) per source
5. **What changed?** — Compare to the previous period (date picker → Compare)

If numbers 1 and 4 grow together, the site is working. If 1 grows and 4 doesn't, you're attracting the wrong visitors.

---

## Privacy & Compliance Basics

- Add a cookie consent banner if you have EU/UK visitors (GDPR/ePrivacy requires consent for analytics cookies).
- GA4 IPs are not stored — location is derived and truncated.
- Link your site's privacy policy in the footer and mention analytics cookies.
- Free alternatives with no cookies needed: Plausible, Fathom, Umami (self-hosted), Matomo (self-hosted).

---

*Guide written for Task 01 — "Set up website analytics" (Beginner, 100 XP).*
*Site: https://zprotons.github.io/analytics-demo-site/ · Repo: https://github.com/ZProtons/analytics-demo-site*
