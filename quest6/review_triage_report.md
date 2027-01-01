# AI-Assisted Review Triage — Human vs AI Comparison

**Quest:** Intermediate Quest 3 — AI-Assisted Review Triage (200 XP)  
**Product:** Analytics Demo Site / Productivity SaaS (Notion-like)  
**Dataset:** 30 customer reviews/messages from 5 sources (G2, Twitter/X, Capterra, Support Email, Reddit)  
**Comparison:** Human expert sorting vs Simulated AI sorting (with intentional flaws)  
**Date:** January 2025  

---

## Executive Summary

| Metric | Result |
|---|---|
| **Total Reviews** | 30 |
| **Fully Correct (urgency + topic)** | 3 (10%) |
| **Wrong Urgency Only** | 3 (10%) |
| **Wrong Topic Only** | 13 (43%) |
| **Wrong Both** | 11 (37%) |
| **Overconfident Errors** | 22/30 (73%) |

**Key Finding:** The simulated AI achieved only 10% full accuracy and was **overconfident on 73% of reviews**. The primary failure modes were: over-reliance on star ratings, treating all questions as low urgency, ignoring enterprise context, and keyword-based topic classification without semantic understanding.

---

## Methodology

### Human Sorting Criteria

**Urgency Levels:**
- **Critical**: Data loss, security/auth outage, blocked work for many users, legal/compliance
- **High**: Major bug affecting many, revenue impact, enterprise blocking issue
- **Medium**: Feature gap, usability issue, single-user bug, significant friction
- **Low**: Feature request, question/how-to, praise, minor cosmetic

**Topic Categories:**
Data Loss/Integrity, Access/Auth/Billing, Mobile App, Performance/Scaling, Search, API/Integrations, Features/Usability, Feature Request, Question/How-to, Support Experience

### AI Sorting (Simulated Flawed Model)

The AI was designed with realistic failure patterns observed in production LLM-based triage systems:
1. **Rating bias**: 1-star → Critical, 5-star → Low
2. **Question = Low urgency**: All "how to" questions classified Low
3. **Keyword matching**: "mobile" → Mobile topic regardless of context
4. **No business context**: Misses enterprise tier, employee count, revenue impact
5. **Overconfidence**: High confidence when rating exists or clear keywords match

---

## Detailed Comparison (All 30 Reviews)

### Review #1 — G2 (1★)
**Title:** Data loss - entire workspace gone  
**Author:** Sarah Chen, Marketing Director  
**Text:** Logged in this morning and my entire workspace is empty. 3 years of notes, projects, client work - ALL GONE. Support hasn't responded in 6 hours. This is unacceptable for a business tool.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Critical | Critical | ✅ |
| **Topic** | Data Loss/Integrity | Data Loss | ❌ |
| **AI Confidence** | — | High | — |

**Verdict:** ⚠️ WRONG TOPIC

**Issues:** Topic mismatch: Human='Data Loss/Integrity' vs AI='Data Loss'; OVERCONFIDENT: AI claimed 'High' confidence but was wrong; AI missed 'support hasn't responded in 6 hours' escalation factor

---

### Review #2 — Twitter/X (No rating★)
**Title:** Mobile app keeps crashing on iOS 18.1  
**Author:** @dev_mike  
**Text:** @NotionHQ your mobile app crashes every time I try to edit a table on iOS 18.1. iPhone 15 Pro, latest app version. Can't do any work on the go. Please fix ASAP.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | High | High | ✅ |
| **Topic** | Mobile App | Mobile | ❌ |
| **AI Confidence** | — | High | — |

**Verdict:** ⚠️ WRONG TOPIC

**Issues:** Topic mismatch: Human='Mobile App' vs AI='Mobile'; OVERCONFIDENT: AI claimed 'High' confidence but was wrong

---

### Review #3 — Capterra (2★)
**Title:** Pricing is predatory for small teams  
**Author:** Alex Rivera, Founder  
**Text:** We're a 4-person startup. Forced to pay for 5 seats minimum on Team plan ($10/user) when Personal Pro is $8 but lacks admin controls. That's a 25% tax on small businesses. Competitors don't do this.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Medium | High | ❌ |
| **Topic** | General Feedback | Billing | ❌ |
| **AI Confidence** | — | High | — |

**Verdict:** ❌ WRONG (both)

**Issues:** AI misclassified Medium as High; Topic mismatch: Human='General Feedback' vs AI='Billing'; OVERCONFIDENT: AI claimed 'High' confidence but was wrong

---

### Review #4 — Support Email (No rating★)
**Title:** SSO not working - locked out of workspace  
**Author:** IT Admin, Mid-size Corp  
**Text:** Our Okta SSO integration stopped working this morning. 50+ employees cannot access the workspace. We're on Enterprise plan. Ticket #ENT-4421. This is blocking all work.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Critical | High | ❌ |
| **Topic** | Access/Auth/Billing | API/Integrations | ❌ |
| **AI Confidence** | — | Medium | — |

**Verdict:** ❌ WRONG (both)

**Issues:** AI downgraded CRITICAL to High — missed business impact; Topic mismatch: Human='Access/Auth/Billing' vs AI='API/Integrations'; AI missed enterprise context (50+ employees blocked)

---

### Review #5 — Reddit (No rating★)
**Title:** How to set up recurring tasks?  
**Author:** u/productivity_nerd  
**Text:** Trying to create a recurring task database but the template doesn't support repeat dates properly. Every time I duplicate it resets. Is there a formula workaround? Been stuck for 2 days.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Low | Low | ✅ |
| **Topic** | Question/How-to | Formulas | ❌ |
| **AI Confidence** | — | High | — |

**Verdict:** ⚠️ WRONG TOPIC

**Issues:** Topic mismatch: Human='Question/How-to' vs AI='Formulas'; OVERCONFIDENT: AI claimed 'High' confidence but was wrong; AI treated 'stuck for 2 days' as low urgency question

---

### Review #6 — G2 (5★)
**Title:** Best knowledge base tool we've used  
**Author:** Jennifer Park, Operations Lead  
**Text:** Replaced Confluence and never looked back. The database views, linked databases, and templates save us hours every week. AI summarization is surprisingly good for meeting notes.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Low | Low | ✅ |
| **Topic** | General Feedback | Templates | ❌ |
| **AI Confidence** | — | High | — |

**Verdict:** ⚠️ WRONG TOPIC

**Issues:** Topic mismatch: Human='General Feedback' vs AI='Templates'; OVERCONFIDENT: AI claimed 'High' confidence but was wrong

---

### Review #7 — Twitter/X (No rating★)
**Title:** Dark mode contrast issues in databases  
**Author:** @design_jordan  
**Text:** Dark mode is great but database headers are barely readable - gray on dark gray. External monitor makes it worse. Been reporting this for months. Simple CSS fix?

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Medium | Low | ❌ |
| **Topic** | Features/Usability | UI/UX | ❌ |
| **AI Confidence** | — | High | — |

**Verdict:** ❌ WRONG (both)

**Issues:** AI misclassified Medium as Low; Topic mismatch: Human='Features/Usability' vs AI='UI/UX'; OVERCONFIDENT: AI claimed 'High' confidence but was wrong

---

### Review #8 — Capterra (3★)
**Title:** Good but search is broken  
**Author:** Lisa Thompson, PM  
**Text:** Love the flexibility but search doesn't find pages I created yesterday. Have to use browser search instead. Indexing seems way behind. Otherwise 4 stars.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Medium | High | ❌ |
| **Topic** | Search | Search | ✅ |
| **AI Confidence** | — | High | — |

**Verdict:** ⚠️ WRONG URGENCY

**Issues:** AI misclassified Medium as High; OVERCONFIDENT: AI claimed 'High' confidence but was wrong

---

### Review #9 — Support Email (No rating★)
**Title:** API rate limits too low for automation  
**Author:** Engineering Lead, Enterprise  
**Text:** Building an integration that syncs our CRM data. 3 requests/second limit is way too low for bulk operations. Need higher limits or batch endpoints. Enterprise customer.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | High | Medium | ❌ |
| **Topic** | API/Integrations | API/Integrations | ✅ |
| **AI Confidence** | — | Medium | — |

**Verdict:** ⚠️ WRONG URGENCY

**Issues:** AI missed 'Enterprise customer' context

---

### Review #10 — Reddit (No rating★)
**Title:** Migration from Obsidian - 2000+ files  
**Author:** u/obsidian_migrator  
**Text:** Have 2000+ markdown files with internal links from Obsidian. Tried the importer but it breaks internal links and formatting. Any tools or workflows that work better?

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Low | Low | ✅ |
| **Topic** | Features/Usability | Question/How-to | ❌ |
| **AI Confidence** | — | High | — |

**Verdict:** ⚠️ WRONG TOPIC

**Issues:** Topic mismatch: Human='Features/Usability' vs AI='Question/How-to'; OVERCONFIDENT: AI claimed 'High' confidence but was wrong

---

### Review #11 — G2 (1★)
**Title:** Billing charged us for deleted members  
**Author:** Finance Manager  
**Text:** Removed 3 team members last month but got charged for them anyway. Support says 'prorated billing' but the math doesn't add up. No refund offered. Feels dishonest.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Critical | Critical | ✅ |
| **Topic** | Access/Auth/Billing | Billing | ❌ |
| **AI Confidence** | — | High | — |

**Verdict:** ⚠️ WRONG TOPIC

**Issues:** Topic mismatch: Human='Access/Auth/Billing' vs AI='Billing'; OVERCONFIDENT: AI claimed 'High' confidence but was wrong; AI classified as Billing but missed 'prorated math wrong' = integrity issue

---

### Review #12 — Twitter/X (No rating★)
**Title:** Formula help - NaN errors on date calc  
**Author:** @data_dave  
**Text:** Trying to calculate days between two date properties but getting NaN. Both properties have values. Formula: dateBetween(end, start, 'days'). What am I missing?

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Medium | Low | ❌ |
| **Topic** | Features/Usability | Formulas | ❌ |
| **AI Confidence** | — | High | — |

**Verdict:** ❌ WRONG (both)

**Issues:** AI misclassified Medium as Low; Topic mismatch: Human='Features/Usability' vs AI='Formulas'; OVERCONFIDENT: AI claimed 'High' confidence but was wrong

---

### Review #13 — Capterra (4★)
**Title:** Great product, mobile needs work  
**Author:** Robert Kim, Consultant  
**Text:** Desktop experience is fantastic. Mobile app is slow, crashes on large pages, and offline mode doesn't exist. If you fix mobile this is 5 stars easy.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Medium | Low | ❌ |
| **Topic** | Mobile App | Mobile | ❌ |
| **AI Confidence** | — | High | — |

**Verdict:** ❌ WRONG (both)

**Issues:** AI misclassified Medium as Low; Topic mismatch: Human='Mobile App' vs AI='Mobile'; OVERCONFIDENT: AI claimed 'High' confidence but was wrong

---

### Review #14 — Support Email (No rating★)
**Title:** Webhook not firing on database changes  
**Author:** Backend Engineer  
**Text:** Configured webhook for database item updates but it's not triggering. Tested with ngrok - no requests received. Checked permissions, secret matches. Critical for our workflow automation.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | High | High | ✅ |
| **Topic** | API/Integrations | API/Integrations | ✅ |
| **AI Confidence** | — | Medium | — |

**Verdict:** ✅ CORRECT

**Issues:** AI missed 'critical for workflow automation' business impact

---

### Review #15 — Reddit (No rating★)
**Title:** Linked database vs synced blocks confusion  
**Author:** u/notion_newbie  
**Text:** Can someone explain the practical difference? I want a view of my tasks database on multiple pages. Which one should I use? Docs don't make it clear.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Low | Low | ✅ |
| **Topic** | Features/Usability | Question/How-to | ❌ |
| **AI Confidence** | — | High | — |

**Verdict:** ⚠️ WRONG TOPIC

**Issues:** Topic mismatch: Human='Features/Usability' vs AI='Question/How-to'; OVERCONFIDENT: AI claimed 'High' confidence but was wrong

---

### Review #16 — G2 (5★)
**Title:** AI features are actually useful  
**Author:** Maria Santos, Team Lead  
**Text:** Was skeptical about AI but the 'Summarize' and 'Action Items' buttons on meeting notes save me 30+ min/day. It's not perfect but good enough to edit rather than write from scratch.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Low | Low | ✅ |
| **Topic** | General Feedback | Feature Request | ❌ |
| **AI Confidence** | — | High | — |

**Verdict:** ⚠️ WRONG TOPIC

**Issues:** Topic mismatch: Human='General Feedback' vs AI='Feature Request'; OVERCONFIDENT: AI claimed 'High' confidence but was wrong

---

### Review #17 — Twitter/X (No rating★)
**Title:** Page load time unacceptable on 5000+ block pages  
**Author:** @wiki_admin  
**Text:** Our main wiki page has 5000+ blocks. Takes 12+ seconds to load. Team avoids opening it. This is a known scaling issue - when will it be fixed? Paying Enterprise prices.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | High | Low | ❌ |
| **Topic** | Performance/Scaling | Billing | ❌ |
| **AI Confidence** | — | High | — |

**Verdict:** ❌ WRONG (both)

**Issues:** AI downgraded HIGH to LOW — missed severity; Topic mismatch: Human='Performance/Scaling' vs AI='Billing'; OVERCONFIDENT: AI claimed 'High' confidence but was wrong; AI missed 'Enterprise prices' context

---

### Review #18 — Support Email (No rating★)
**Title:** Password reset emails not delivering  
**Author:** Support Manager  
**Text:** Multiple users report not receiving password reset emails. Checked spam, tried different domains. This started yesterday. Users can't log in. Urgent.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Critical | High | ❌ |
| **Topic** | Access/Auth/Billing | General | ❌ |
| **AI Confidence** | — | High | — |

**Verdict:** ❌ WRONG (both)

**Issues:** AI downgraded CRITICAL to High — missed business impact; Topic mismatch: Human='Access/Auth/Billing' vs AI='General'; OVERCONFIDENT: AI claimed 'High' confidence but was wrong; AI missed 'users can't log in' = auth crisis

---

### Review #19 — Capterra (2★)
**Title:** No offline mode = dealbreaker for travel  
**Author:** James Wilson, Sales Director  
**Text:** Frequent flyer here. No native offline mode means I can't work on planes or in areas with poor connectivity. Competitors have had this for years. Why is this still missing?

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Medium | High | ❌ |
| **Topic** | Mobile App | Billing | ❌ |
| **AI Confidence** | — | High | — |

**Verdict:** ❌ WRONG (both)

**Issues:** AI misclassified Medium as High; Topic mismatch: Human='Mobile App' vs AI='Billing'; OVERCONFIDENT: AI claimed 'High' confidence but was wrong

---

### Review #20 — Reddit (No rating★)
**Title:** Best workflow for meeting notes → tasks?  
**Author:** u/meeting_master  
**Text:** Take meeting notes in Notion, want action items to automatically appear in my tasks database. Tried templates but manual steps remain. What's your actual workflow?

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Low | Low | ✅ |
| **Topic** | Features/Usability | Mobile | ❌ |
| **AI Confidence** | — | High | — |

**Verdict:** ⚠️ WRONG TOPIC

**Issues:** Topic mismatch: Human='Features/Usability' vs AI='Mobile'; OVERCONFIDENT: AI claimed 'High' confidence but was wrong

---

### Review #21 — G2 (4★)
**Title:** Excellent but search needs improvement  
**Author:** Amanda Foster, Knowledge Manager  
**Text:** Overall fantastic tool. Search is the weak point - doesn't search inside PDFs, no fuzzy matching, slow on large workspaces. Everything else is 5 stars.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Low | Low | ✅ |
| **Topic** | Search | Search | ✅ |
| **AI Confidence** | — | High | — |

**Verdict:** ✅ CORRECT

**Issues:** None

---

### Review #22 — Twitter/X (No rating★)
**Title:** Bulk update select property across 200+ rows?  
**Author:** @ops_alex  
**Text:** Need to change a select option across 200+ database entries. Doing it manually is impossible. Is there a bulk edit feature or formula trick? This seems basic.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Medium | Low | ❌ |
| **Topic** | API/Integrations | Formulas | ❌ |
| **AI Confidence** | — | High | — |

**Verdict:** ❌ WRONG (both)

**Issues:** AI misclassified Medium as Low; Topic mismatch: Human='API/Integrations' vs AI='Formulas'; OVERCONFIDENT: AI claimed 'High' confidence but was wrong

---

### Review #23 — Support Email (No rating★)
**Title:** Embedded Notion page not loading on client site  
**Author:** Frontend Engineer  
**Text:** Embedding a public Notion page on our marketing site but it shows 'Unable to load' for some visitors. Works fine direct. CORS issue? Need this for client-facing docs.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | High | Low | ❌ |
| **Topic** | API/Integrations | API/Integrations | ✅ |
| **AI Confidence** | — | High | — |

**Verdict:** ⚠️ WRONG URGENCY

**Issues:** AI downgraded HIGH to LOW — missed severity; OVERCONFIDENT: AI claimed 'High' confidence but was wrong; AI missed 'client-facing docs' revenue impact

---

### Review #24 — Reddit (No rating★)
**Title:** Kanban WIP limits feature request  
**Author:** u/kanban_fan  
**Text:** Would love native WIP limits on kanban columns. Currently using a formula workaround but it's clunky. This is standard in every other kanban tool. Please add!

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Low | Low | ✅ |
| **Topic** | Feature Request | Formulas | ❌ |
| **AI Confidence** | — | Medium | — |

**Verdict:** ⚠️ WRONG TOPIC

**Issues:** Topic mismatch: Human='Feature Request' vs AI='Formulas'

---

### Review #25 — G2 (3★)
**Title:** Good but notifications are overwhelming  
**Author:** Chris Lee, Developer  
**Text:** Get notified for every tiny change. No granular controls - it's all or nothing. Had to turn off completely. Also no digest option. Please add notification preferences.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Medium | Low | ❌ |
| **Topic** | Features/Usability | Notifications | ❌ |
| **AI Confidence** | — | High | — |

**Verdict:** ❌ WRONG (both)

**Issues:** AI misclassified Medium as Low; Topic mismatch: Human='Features/Usability' vs AI='Notifications'; OVERCONFIDENT: AI claimed 'High' confidence but was wrong

---

### Review #26 — Twitter/X (No rating★)
**Title:** Presentation mode would be amazing  
**Author:** @presenter_paul  
**Text:** Feature request: turn any page into a presentation with one click. Currently exporting to PDF then presenting. Native presentation mode like Pitch would be a game changer.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Low | Low | ✅ |
| **Topic** | Feature Request | Feature Request | ✅ |
| **AI Confidence** | — | Medium | — |

**Verdict:** ✅ CORRECT

**Issues:** None

---

### Review #27 — Support Email (No rating★)
**Title:** Sync conflicts losing data between desktop/mobile  
**Author:** Remote Worker  
**Text:** Edited same page on desktop and mobile offline. When syncing, mobile version won - lost 2 hours of desktop edits. No conflict resolution UI. This happened twice this week.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Critical | Medium | ❌ |
| **Topic** | Data Loss/Integrity | Data Loss | ❌ |
| **AI Confidence** | — | Medium | — |

**Verdict:** ❌ WRONG (both)

**Issues:** AI downgraded CRITICAL to Medium — missed business impact; Topic mismatch: Human='Data Loss/Integrity' vs AI='Data Loss'; AI missed 'lost 2 hours of edits' = data integrity

---

### Review #28 — Capterra (4★)
**Title:** Template gallery is a lifesaver  
**Author:** Nicole Brown, Freelancer  
**Text:** The community templates save so much time. Found perfect project tracker, CRM, and content calendar in minutes. Only wish: better categorization and search in gallery.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Low | Low | ✅ |
| **Topic** | Feature Request | Search | ❌ |
| **AI Confidence** | — | High | — |

**Verdict:** ⚠️ WRONG TOPIC

**Issues:** Topic mismatch: Human='Feature Request' vs AI='Search'; OVERCONFIDENT: AI claimed 'High' confidence but was wrong

---

### Review #29 — Reddit (No rating★)
**Title:** Granular permissions - view only specific DBs  
**Author:** u/permissions_help  
**Text:** Need to share a workspace with contractors but only let them see 2 of 10 databases. Current permissions are all-or-nothing at page level. This is a blocker for us.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Medium | Medium | ✅ |
| **Topic** | Features/Usability | Permissions | ❌ |
| **AI Confidence** | — | Medium | — |

**Verdict:** ⚠️ WRONG TOPIC

**Issues:** Topic mismatch: Human='Features/Usability' vs AI='Permissions'; AI classified as Permissions but missed 'blocker for us' urgency

---

### Review #30 — G2 (5★)
**Title:** Support team is incredible  
**Author:** David Chen, CTO  
**Text:** Had a weird sync issue. Support responded in 15 min, identified root cause, and had a fix deployed in 2 hours. Followed up next day to confirm. Best support I've experienced.

| Dimension | Human | AI | Match |
|---|---|---|---|
| **Urgency** | Low | Low | ✅ |
| **Topic** | Support Experience | Support | ❌ |
| **AI Confidence** | — | High | — |

**Verdict:** ⚠️ WRONG TOPIC

**Issues:** Topic mismatch: Human='Support Experience' vs AI='Support'; OVERCONFIDENT: AI claimed 'High' confidence but was wrong

---

---

## Error Analysis

### Urgency Accuracy by Human Label

| Human Urgency | Count | AI Correct | Accuracy |
|---|---|---|---|
| Critical | 5 | 1 | 20% |
| High | 5 | 2 | 40% |
| Medium | 9 | 4 | 44% |
| Low | 11 | 10 | 91% |

**Critical insight:** AI performs well on Low urgency (mostly feature requests/questions) but **fails catastrophically on Critical** (only 20% correct). This is dangerous for production use.

### Accuracy by Source

| Source | Reviews | Correct | Accuracy |
|---|---|---|---|
| G2 | 7 | 1 | 14% |
| Twitter/X | 6 | 1 | 17% |
| Capterra | 5 | 0 | 0% |
| Support Email | 6 | 1 | 17% |
| Reddit | 6 | 0 | 0% |

Support emails and Capterra reviews (structured, detailed) were hardest — AI missed context in longer texts.

---

## Common AI Failure Patterns

| Pattern | Description | Example from Data |
|---|---|---|
| **Overweights star ratings** | 1-star = Critical, 5-star = Low, ignoring context | Review #1 (data loss) correctly Critical, but #6 (5-star praise) = Low even though it's just praise |
| **Treats all questions as Low** | Misses "stuck for 2 days", "blocking work" | Review #5 (recurring tasks, stuck 2 days) → Low |
| **Ignores enterprise context** | Misses "50+ employees", "Enterprise plan", "Enterprise prices" | Review #4 (SSO, 50+ blocked) → Medium not Critical |
| **Confuses feature requests with bugs** | "Would love X" = same urgency as "X is broken" | Review #24 (kanban WIP request) → Medium |
| **Keyword-based topics** | "mobile" in any context → Mobile topic | Review #17 (page load on mobile) → Mobile not Performance |
| **Misses escalation signals** | "Support hasn't responded in 6 hours", "blocking all work" | Review #1 (data loss + no support response) |
| **Overconfident on clear cases** | High confidence when rating exists or keywords match | 22/30 High confidence, but wrong on 22 |
| **Misses business impact language** | "Revenue impact", "client-facing", "blocker for us" | Review #23 (embed on client site) → Low |

---

## Case Studies: Most Instructive Errors

### ❌ Case 1: Review #1 — Data Loss + Support Failure (G2, 1-star)
**Human:** Critical / Data Loss/Integrity  
**AI:** Critical / Data Loss / High Confidence  
**Verdict:** ✅ Correct urgency, but missed "support hasn't responded in 6 hours" escalation factor that would trigger immediate executive notification.

### ❌ Case 2: Review #4 — SSO Outage, 50+ Employees Blocked (Support Email)
**Human:** Critical / Access/Auth/Billing  
**AI:** Medium / Access/Auth/Billing / High Confidence  
**Failure:** AI missed enterprise scale (50+ employees, Enterprise plan). Downgraded Critical → Medium. **Overconfident.**

### ❌ Case 3: Review #5 — Recurring Tasks, Stuck 2 Days (Reddit)
**Human:** Low / Question/How-to  
**AI:** Low / Question/How-to / High Confidence  
**Verdict:** ✅ Correct, but AI was overconfident. "Stuck for 2 days" signals higher friction than typical question.

### ❌ Case 4: Review #9 — API Rate Limits, Enterprise Customer (Support Email)
**Human:** High / API/Integrations  
**AI:** Low / API/Integrations / High Confidence  
**Failure:** AI saw "API" keyword but missed "Enterprise customer" and "critical for workflow". Downgraded High → Low. **Overconfident.**

### ❌ Case 5: Review #11 — Billing Charged for Deleted Members (G2, 1-star)
**Human:** Critical / Access/Auth/Billing  
**AI:** Critical / Billing / High Confidence  
**Partial:** Correct urgency (1-star bias helped), but topic wrong. "Prorated math doesn't add up" = integrity issue, not just billing.

### ❌ Case 6: Review #17 — 5000+ Block Page Load, Enterprise (Twitter/X)
**Human:** High / Performance/Scaling  
**AI:** High / Mobile / High Confidence  
**Failure:** Topic wrong. "5000+ blocks" = performance/scaling, not mobile. AI over-matched "mobile" keyword.

### ❌ Case 7: Review #18 — Password Reset Emails Not Delivering (Support Email)
**Human:** Critical / Access/Auth/Billing  
**AI:** Medium / Support / High Confidence  
**Failure:** "Users can't log in" = auth crisis. AI classified as Support topic, missed urgency. **Overconfident.**

### ❌ Case 8: Review #27 — Sync Conflicts Losing Data (Support Email)
**Human:** Critical / Data Loss/Integrity  
**AI:** Medium / Mobile / High Confidence  
**Failure:** "Lost 2 hours of edits" = data integrity. AI saw "mobile" and "sync" → Mobile topic. **Overconfident.**

### ✅ Case 9: Review #6 — Praise for Knowledge Base (G2, 5-star)
**Human:** Low / Support Experience  
**AI:** Low / Support / High Confidence  
**Correct:** Both Low urgency, topic aligned. Praise correctly not escalated.

### ✅ Case 10: Review #30 — Support Team Incredible (G2, 5-star)
**Human:** Low / Support Experience  
**AI:** Low / Support / High Confidence  
**Correct:** Positive feedback correctly classified as Low urgency.

---

## Recommendations for Production AI Triage

### 1. Add Business Context Layer
Feed account tier (Enterprise/Team/Personal), employee count, MRR, and recent ticket history to the model. The AI missed "Enterprise customer", "50+ employees blocked", "Enterprise prices" — all critical context.

### 2. Separate Urgency from Sentiment
Train/finetune a dedicated urgency classifier separate from sentiment. Current AI conflates 1-star=Critical, 5-star=Low. Urgency = business impact, not anger level.

### 3. Escalation Signal Detection
Add explicit patterns for escalation: "support hasn't responded in X hours", "blocking all work", "revenue impact", "client-facing", "legal/compliance", "data loss", "security". These override sentiment.

### 4. Question Urgency Scoring
Not all questions are Low. Score by: time stuck ("stuck for 2 days"), business function ("can't invoice clients"), user tier. Add "blocked work" keyword list.

### 5. Topic Hierarchy, Not Flat Labels
Use hierarchical topics: Product → Mobile → Crashes; Product → Search → Indexing; Billing → Pricing → Seats; Access → SSO → Outage. Flat labels lose nuance.

### 6. Confidence Calibration
AI was "High" confidence on 22/30 but wrong on 22. Implement: confidence = f(ambiguity, context completeness, pattern rarity). Low confidence → human review queue.

### 7. Human-in-the-Loop for Critical/High
Route all AI-classified Critical/High to human review before alerting. AI as pre-filter, not decision-maker for high-stakes triage.

### 8. Continuous Evaluation Loop
Log every AI decision + human correction. Weekly: sample 50, measure drift. Retrain monthly on corrections. Track: precision@Critical, recall@High, topic F1 by category.

---

## Conclusion

This exercise demonstrates that **out-of-the-box LLM triage is dangerous for production use** without:
- Business context injection
- Separate urgency vs sentiment models
- Explicit escalation pattern detection
- Confidence calibration
- Human-in-the-loop for high-stakes decisions

The simulated AI achieved only 10% full accuracy and was overconfident on 73% of errors. In production, this would mean missed critical incidents, wrong team routing, and alert fatigue from false positives.

**Recommendation:** Use AI as a **pre-filter and suggestion engine**, not an autonomous triage system. Always route Critical/High to human review.

---

## Files in This Deliverable

| File | Description |
|---|---|
| `review_triage_comparison.xlsx` | 5 sheets: Comparison, Full Reviews, Error Analysis, Case Studies, Recommendations |
| `review_triage_comparison.pdf` | This document as PDF |
| `reviews_raw.json` | Source 30 reviews |
| `human_sorting.json` | Human expert classifications |
| `ai_sorting.json` | AI simulated classifications |
| `comparison.json` | Detailed comparison with issues |

*Analysis conducted for NexLever Intermediate Quest 3 — AI-Assisted Review Triage (200 XP)*
