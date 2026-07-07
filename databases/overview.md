---
type: Concept
title: Databases - Overview
description: Documentation for Databases - Overview
resource: https://docs.dataforseo.com/v3/databases/overview
tags: [databases, overview]
timestamp: 2026-07-05T19:31:51.325Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
DataForSEO Databases provide private, manageable access to massive volumes of structured data, including SERP, keyword, app store, business, backlink, and domain records. Designed for large-scale enterprise SEO and marketing analytics, these databases are deliverable in JSON or CSV formats directly to cloud storage solutions.

---

### Important Parameters
* **Database Type/Source:** Specifies the target platform (e.g., Google, Bing, Amazon, Google Play, App Store, Backlinks, Business Listings, or Domains).
* **Location/TLD:** Determines the geographic region or Top-Level Domain scope for the data (e.g., Google SERPs collected across 67 regions).
* **Format:** The delivery file format, restricted to either `JSON` or `CSV` depending on the specific database selected.
* **Credentials:** API authentication requires user credentials obtained from the DataForSEO API access dashboard.

---

### Constraints
* **Geographic Restrictions:** Due to geopolitics, all target search and listing locations within Russia and Belarus are entirely unsupported across all databases.
* **Update Cycles:** SERP and business listing databases update gradually over a 60 to 90-day cycle; keyword databases update monthly during the second half of the month.
* **Keyword Data Retention:** If no data is returned from the source for a keyword over 3 consecutive months, its update frequency drops to once every 6 months until data is successfully received again.
* **Historical Limits:** Historical Google SERP data is strictly limited to records starting from `2021-08-01`, while Historical Google Keyword data starts from `2019-01-01`.

<!-- AUTO:child-links -->
## Pages in this section

- [backlink summary](backlink_summary.md)
- [business listings](business_listings.md)
- [domains](domains.md)
- [amazon](amazon/index.md)
- [app store](app_store/index.md)
- [bing](bing/index.md)
- [google](google/index.md)
- [google play](google_play/index.md)
<!-- /AUTO:child-links -->
