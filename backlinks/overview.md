---
type: Concept
title: Backlinks - Overview
description: Documentation for Backlinks - Overview
resource: https://docs.dataforseo.com/v3/backlinks/overview
tags: [backlinks, overview]
timestamp: 2026-07-05T18:52:41.414Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The DataForSEO Backlinks API is a real-time, live-index crawler that provides detailed backlink profiles, referring domains, and related metrics for domains, subdomains, and webpages. It features a suite of mission-tailored and bulk endpoints designed to deliver instant link-building performance data with advanced filtering and sorting capabilities.

### Important Parameters
* **`target` / `targets`** (string/array): The domain, subdomain, or webpage URL to analyze.
* **`limit`** (integer): The number of results to retrieve in the response.
* **`filters`** (array/string): Custom filtering rules applied to isolate specific backlink metrics without extra costs.
* **`order_by`** (array): Sorting rules to order the retrieved dataset.

### Constraints
* **Retrieval Method:** Supports only the **Live** method (combined request/response, no decoupled POST/GET).
* **Rate Limits:** Maximum of **2,000 API calls per minute**.
* **Concurrency Limit:** Maximum of **30 simultaneous requests** sent at the same time.
* **Bulk Endpoint Limit:** Bulk endpoints are restricted to a maximum of **1,000 targets** (domains, subdomains, or pages) per request.

<!-- AUTO:child-links -->
## Pages in this section

- [database index](database_index.md)
- [filters](filters.md)
- [anchors](anchors/index.md)
- [backlinks](backlinks/index.md)
- [bulk backlinks](bulk_backlinks/index.md)
- [bulk new lost backlinks](bulk_new_lost_backlinks/index.md)
- [bulk new lost referring domains](bulk_new_lost_referring_domains/index.md)
- [bulk pages summary](bulk_pages_summary/index.md)
- [bulk ranks](bulk_ranks/index.md)
- [bulk referring domains](bulk_referring_domains/index.md)
- [bulk spam score](bulk_spam_score/index.md)
- [competitors](competitors/index.md)
- [domain intersection](domain_intersection/index.md)
- [domain pages](domain_pages/index.md)
- [domain pages summary](domain_pages_summary/index.md)
- [history](history/index.md)
- [page intersection](page_intersection/index.md)
- [referring domains](referring_domains/index.md)
- [referring networks](referring_networks/index.md)
- [summary](summary/index.md)
- [timeseries new lost summary](timeseries_new_lost_summary/index.md)
- [timeseries summary](timeseries_summary/index.md)
<!-- /AUTO:child-links -->
