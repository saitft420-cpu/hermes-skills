# Role / service ad landing pages

When Sai asks for "landing pages per service" on a pitch or client site.

## How many

One per **ad campaign that has traffic**, not one per role on the services list. Read the
ads plan (`marketing/01-google-ads-keywords.md`) first: a small account (a few thousand searches,
~A$1,500/month, a handful of booked calls) split across 10+ pages never gives a readable result.
Typical: VA, bookkeeper/accountant, receptionist/customer service, admin. Generic searches keep
the general no-nav page. Say this tradeoff in one table before building, then build on "yes".

Ad pages are not SEO service pages: no nav, noindex, short. Indexable per-role pages (with nav,
unique long copy) are a later job once ads show which roles book calls.

## Build

- One template (`src/templates/role-lp.html`) with `{{slots}}`, filled at build time from a
  data array (`LP_ROLES`: noun, title, lede, rate-guide row id, booking role value, photo + focal
  point, six tasks, FAQ indexes). Pages are generated, not hand-copied.
- Sections: role headline ("Your next <noun>, without the Sydney price tag."), that role's cost
  bars from the client's own rate table, booking card; proof strip; tasks list beside a role photo;
  a short "we handle the employer side" steps band; five role FAQs picked from the client's FAQ;
  final CTA. Every claim comes from the client's material.
- Booking card opens at step 2 with the role chosen: `data-role-preset` on the card, and
  `?role=va|admin|bookkeeper|reception` on the generic page. Override a role stored from an
  earlier visit only while the visitor is at step 1-2, so mid-form progress survives.
- Every lead stores its landing page plus UTM/gclid, so cost per booked call compares by page.
- Update the ads plan's ad-group -> landing-page table to the new URLs.

## Verify

A Playwright check per page (step 2, correct role chip, correct cost figure, FAQ count, no
errors), one full booking from a role page after visiting another role page, `?role=` on the
generic page, plus the face-overlay check and 390px shots.

## Owner must confirm before ads run

The rate figure each page leads with, and one real staff photo per role (AI-looking desk photos
hurt most on a page about hiring that exact role). Placeholder testimonials stay off these pages.
