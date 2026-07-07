---
type: Concept
title: Keywords data - Google ads - Overview
description: Documentation for Keywords data - Google ads - Overview
resource: https://docs.dataforseo.com/v3/keywords_data/google_ads/overview
tags: [keywords_data, google_ads, overview]
timestamp: 2026-07-05T18:09:21.133Z
---
<!-- AUTO:breadcrumbs -->
Up: [keywords data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Ads Keywords Data API provides advertisers and SEO professionals with search volume, traffic metrics, and keyword ideas directly sourced from the Google Ads API. It supports real-time data delivery via the Live method as well as deferred, cost-effective processing through the Standard method.

### Important Parameters
*   **`keywords`** (Array of Strings): Up to 1,000 terms for search volume or ad traffic queries.
*   **`domain`** (String): A website URL used to generate up to 2,000 site-specific keyword ideas.
*   **`location`** (String/Integer): Target geographical area, matching Google Geographical Targeting codes.
*   **`postback_url` / `pingback_url`** (String): Endpoint URLs used in the Standard method for automated task completion notifications.

### Constraints
*   **Prohibited Content:** Data is unavailable for keywords related to restricted categories under the Google Advertising Policy (e.g., weapons, tobacco, drugs, violence).
*   **Live Endpoint Rate Limit:** Maximum of 12 requests per minute per account.
*   **General API Rate Limit:** Maximum of 2,000 API calls per minute (can be increased upon request).
*   **Keyword & Term Limits:** Up to 1,000 terms for Search Volume/Ad Traffic, 20 seed terms for Keywords for Keywords (returning up to 20,000 results), and 1 domain for Keywords for Site.

<!-- AUTO:child-links -->
## Pages in this section

- [languages](languages.md)
- [locations](locations.md)
- [status](status.md)
- [ad traffic by keywords](ad_traffic_by_keywords/index.md)
- [keywords for keywords](keywords_for_keywords/index.md)
- [keywords for site](keywords_for_site/index.md)
- [search volume](search_volume/index.md)
<!-- /AUTO:child-links -->
