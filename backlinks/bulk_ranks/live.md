---
type: Concept
title: Backlinks - Bulk ranks - Live
description: Documentation for Backlinks - Bulk ranks - Live
resource: https://docs.dataforseo.com/v3/backlinks/bulk_ranks/live
tags: [backlinks, bulk_ranks, live]
timestamp: 2026-07-05T18:56:36.807Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Bulk Ranks API

This endpoint provides real-time rank scores for specified domains, subdomains, and webpages based on the number of referring domains pointing to them. The scoring system functions similarly to Google's PageRank algorithm, allowing users to measure online authority on a configurable scale.

#### Endpoint
* **Method:** `POST`
* **URL:** `https://api.dataforseo.com/v3/backlinks/bulk_ranks/live`

#### Key Parameters

* **`targets`** *(array of strings, Required)*: An array of up to 1,000 domains, subdomains, or webpages to evaluate. Domains and subdomains must be entered without `https://` or `www.`, while absolute URLs must include the protocol (`http://` or `https://`).
* **`rank_scale`** *(string, Optional)*: Defines the rank scoring scale. Accepted values are `one_hundred` (0–100 scale) and `one_thousand` (0–1000 scale, default).
* **`tag`** *(string, Optional)*: A user-defined task identifier (up to 255 characters) returned in the response to help match responses to requests.

#### Constraints
* **Rate Limits:** Maximum of 2,000 API calls per minute.
* **Concurrency:** Up to 30 simultaneous requests allowed.
* **Data Format:** Requests must be sent as JSON-formatted payloads with UTF-8 encoding.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
