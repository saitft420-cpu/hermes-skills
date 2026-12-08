# Workstream briefs and what each must deliver

## 1. Google Ads keywords (see skill google-ads-keyword-research)
Seed -> expanded list grouped by role/service and intent (transactional / commercial / informational); launch only
transactional + strong commercial. CSV columns: keyword, intent, ad group, match type, volume, bid range (local
currency), status (launch / phase 2 / exclude), source. Plus: negatives (jobs, salary, work from home, course, free),
campaign/ad-group -> landing page map, budget scenarios at 3 monthly levels (cheapest-first vs intent-first, booked
calls at stated conversion rates), competitor ad copy with last-shown dates, Keyword Planner verification list.
Expect: B2B niche markets are small; job-seeker searches often outnumber buyer searches on generic role terms.

## 2. Local SEO (one-time setup)
Audit the existing Google Business Profile (category, reviews, photos, hours, NAP) vs 2-3 competitors; search the
client's name and every phone number across directories (Yellow Pages, True Local, Hotfrog, StartLocal, Yelp,
LinkedIn, Bing Places, Apple Business Connect, Clutch, GoodFirms, business-register/ABN lookup) and record each NAP.
Deliver: canonical NAP with owner decisions flagged, field-by-field GBP checklist with drafted description
(<=750 chars), directory table (status, action, cost), review-request process with SMS/email templates and reply
templates (no gating or incentives, per Google policy), show-address vs service-area recommendation.
Check: phones/addresses may belong to an owner's other business; the registered business name may sit under a
different legal entity than the site's ABN.

## 3. Booking form + CRM drop-offs (spec only)
Contact step first (name, mobile, email, unticked call/SMS consent), then qualifying steps. In GoHighLevel:
- Forms save nothing until final submit; Surveys can create a contact from slide-1 fields, but no workflow trigger
  fires on a partial survey. Recommended: keep the site's own form and POST each step to a GHL inbound webhook
  (premium trigger, billed per run after a free allowance; confirm cost) with UTMs/click IDs in custom fields.
- "Add to Google Ads" conversion action doesn't support appointment triggers: send booked meetings via a GTM tag on
  the thank-you page (enhanced conversions) or offline import. Meta CAPI accepts appointment booked.
- Tags taxonomy (`src:*`, `dropoff:*`, `lm:*`, `intent:book-click`, `booked`), workflows with wait + booked?
  check, separate setter smart lists per source, call cadence and short script, pipeline stages, cost per booked
  meeting reporting. Trigger links in nurture emails catch book-clicks that never reach step 1.
- AU: personal mobiles can be on the Do Not Call Register (consent matters); telemarketing 9am-8pm weekdays,
  9am-5pm Saturday, never Sunday/national public holidays, so "same day" = same calling day.

## 4. Social platform choice
List every account (followers, last post date, engagement on ~10 posts, content types) and judge whether the
audience is buyers or job seekers: staffing/recruiting pages often skew to applicants; give the 2-minute Insights
check (top countries) when logged-out data can't show it. Check Meta Ad Library and LinkedIn Ad Library for the
client and competitors. Pull sourced platform reach and B2B cost-per-lead. Recommend ONE platform with a scored
table, runner-up trade-off, and switch conditions (cost per booked call after 6-8 weeks, budget size, founder posting).

## 5. Content, ads, lead magnet, email series
Research real buyer questions and objections (Reddit, local forums, competitor FAQs, regulator/legal rulings). Deliver
4-5 pillars each with a pillar piece and 8-12 cluster posts tagged TOFU/MOFU + format, a 4-week daily calendar,
lead-magnet keep/refresh/replace call, 6-8 BOFU ad concepts (hook, body, CTA book vs download, creative), a 4-5
email series with one book link each and exit-on-booking, and measurement on cost per booked meeting (kill/scale rules
on spend thresholds; ROAS waits when there is one closer and long cycles). Use only claims the client makes; list
what the owner must confirm (legal employer, prices, savings figures, call length).

## 6. Multi-brand owner: lead-gen strategy + personal brand
When one owner runs several brands and asks for "a plan for each brand, networking to posting to podcasts, personal
branding", split into files under `<project>/marketing/leadgen/` (one child each, parallel):
- `01-trends.md`: sourced current trends (founder-led LinkedIn, events/chambers, referral partners, outbound law,
  AI search/GEO, short video, podcast guesting evidence, sector-specific shifts and regulation), ending in a table
  trend -> meaning per brand -> do/skip.
- `02-personal-brand-and-podcasts.md`: audit of the owner's public presence; one umbrella identity with pillars mapped
  to brands (expert in each field, not a salesman for each logo); 2-3 positioning options, rewritten headline/About;
  weekly rhythm with owner time capped (~2 h/week, VA turns interviews into posts); 15-25 real, active podcasts
  checked for last episode and guest policy, pitch angles, sample pitch, one-sheet, booking tools with costs,
  repurposing; speaking/events with dates.
- One file per brand (or per sector when two brands share one, e.g. two care providers in one file with a
  positioning split): ICPs and where they gather, named networking venues/chapters/associations, referral partner
  program (compliant fees), outbound cadence within platform limits and spam law, posting + daily engagement
  routine, workshops/webinars, lead magnets, competitor moves, KPI estimates with method, lean/standard/push budgets,
  90-day rollout, site fixes. A brand with existing channel files gets a 5-8 line summary of them, not a redo.
Then synthesise `00-master-plan.md`: cross-brand calendar, who-does-what weekly rhythm, budget tiers, owner
decisions; build the viewer (step 6) and a .docx if the client got one before.
