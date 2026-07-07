---
type: Concept
title: Databases - Domains
description: Documentation for Databases - Domains
resource: https://docs.dataforseo.com/v3/databases/domains
tags: [databases, domains]
timestamp: 2026-07-05T19:35:40.612Z
---
<!-- AUTO:breadcrumbs -->
Up: [databases overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Whois Domains Database provides access to millions of registered domain entries containing WHOIS records, SEO performance metrics, and backlink data. This database is available for download in JSON and CSV formats to facilitate deep traffic and domain status analysis.

---

### Important Parameters

#### Domain & Registration Metadata
*   **`domain`** (string, Required): The target domain name.
*   **`created_datetime`** (string): Registration date and time in ISO 8601 format (`YYYY-MM-DDThh:mm:ss.sssssssZ`).
*   **`expiration_datetime`** (string): The date and time when the domain space is set to expire.
*   **`registered`** (boolean): Current registration status; if false, the domain is expired.

#### Traffic & SEO Metrics
*   **`metrics.organic`** (array): Monthly organic search performance database fields.
    *   **`etv`** (float): Estimated Traffic Volume calculated from CTR and search volume.
    *   **`estimated_paid_traffic_cost`** (float): Equivalent CPC cost (USD) of the organic traffic.
*   **`metrics.paid`** (array): Paid search performance data, tracking positive keyword positions (`pos_1` to `pos_100`) and monthly advertising traffic volume/cost.

#### Backlinks & Trust Data
*   **`backlinks_info`** (object): Consolidated backlink profile metrics.
    *   **`referring_domains`** (integer): Total number of unique referring domains pointing to the target.
    *   **`backlinks`** (integer): Combined count of standard `dofollow` and `nofollow` link paths.

---

### Constraints
*   **Time-Sensitive Expirations**: Expired domains (`registered: false`) are only retained within the database for a short grace period before being purged.
*   **Timestamp Standardization**: Majority of datetime fields strictly utilize the ISO 8601 format with millisecond precision, except for `backlinks_info.time_update` which follows the `"yyyy-mm-dd hh-mm-ss +00:00"` format.
