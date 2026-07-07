---
type: Concept
title: Dataforseo labs - Google - Overview
description: Documentation for Dataforseo labs - Google - Overview
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/overview
tags: [dataforseo_labs, google, overview]
timestamp: 2026-07-05T18:36:11.111Z
---
<!-- AUTO:breadcrumbs -->
Up: [dataforseo labs overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google in DataForSEO Labs API provides instant, Live retrieval of comprehensive search analytics, keyword research, and competitor intelligence data powered by databases containing over 4.8 billion keywords. It enables users to analyze search volume, ranking metrics, domain intersections, and historical SERPs without requiring asynchronous request-response queues.

### Important Constraints
*   **Method Support:** Only supports the instant **Live** method of data retrieval (no separate POST/GET staging required).
*   **Rate Limits:** Maximum of **2,000 API calls per minute**.
*   **Concurrency Limits:** Maximum of **30 simultaneous requests** can be sent at any one time.
*   **Authentication:** Requires account API credentials (security login and password) to be passed with calls.

### Key Parameters
*   **target / domain:** The seed domain, subdomain, or specific URL for which you want to retrieve keyword, ranking, and competitor traffic metrics.
*   **keyword / keywords:** The seed keyword(s) or lists of up to 1,000 keywords to analyze for search volume, difficulty, search intent, and overview metrics.
*   **category:** Specific market-based categories aligned with Google Ads taxonomy for localized keyword and traffic estimations.
*   **date / date ranges:** Used in historical endpoints to specify timelines for tracking rank history and featured snippet SERP data back to 2019.

<!-- AUTO:child-links -->
## Pages in this section

- [app competitors](app_competitors/index.md)
- [app intersection](app_intersection/index.md)
- [available history](available_history/index.md)
- [bulk app metrics](bulk_app_metrics/index.md)
- [bulk keyword difficulty](bulk_keyword_difficulty/index.md)
- [bulk traffic estimation](bulk_traffic_estimation/index.md)
- [categories for domain](categories_for_domain/index.md)
- [categories for keywords](categories_for_keywords/index.md)
- [competitors domain](competitors_domain/index.md)
- [domain intersection](domain_intersection/index.md)
- [domain metrics by categories](domain_metrics_by_categories/index.md)
- [domain rank overview](domain_rank_overview/index.md)
- [historical bulk traffic estimation](historical_bulk_traffic_estimation/index.md)
- [historical keyword data](historical_keyword_data/index.md)
- [historical rank overview](historical_rank_overview/index.md)
- [historical serps](historical_serps/index.md)
- [keyword ideas](keyword_ideas/index.md)
- [keyword overview](keyword_overview/index.md)
- [keyword suggestions](keyword_suggestions/index.md)
- [keywords for app](keywords_for_app/index.md)
- [keywords for categories](keywords_for_categories/index.md)
- [keywords for site](keywords_for_site/index.md)
- [page intersection](page_intersection/index.md)
- [ranked keywords](ranked_keywords/index.md)
- [related keywords](related_keywords/index.md)
- [relevant pages](relevant_pages/index.md)
- [search intent](search_intent/index.md)
- [serp competitors](serp_competitors/index.md)
- [subdomains](subdomains/index.md)
- [top searches](top_searches/index.md)
<!-- /AUTO:child-links -->
