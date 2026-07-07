---
type: Concept
title: Dataforseo labs - Google - Page intersection - Live
description: Documentation for Dataforseo labs - Google - Page intersection - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/page_intersection/live
tags: [dataforseo_labs, google, page_intersection, live]
timestamp: 2026-07-05T18:35:40.420Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves keyword intersection data across multiple user-specified Web pages, delivering detailed organic, paid, local pack, and featured snippet SERP performance metrics. It provides valuable integration metadata including SEO difficulty, Google search volume, clickstream-based audience distributions, and backlink authority profiles.

---

### Important Parameters

#### Request/Response Controls
*   **`pages`** (object): Specifies the target URLs (from 1 up to 20 keys) to analyze and cross-reference for keyword intersections.
*   **`exclude_pages`** (array): Submits list of URLs to filter out from final query result sets.
*   **`include_clickstream_data`** (boolean, *implied control*): Must be explicitly set to `true` to populate metrics within the execution's `clickstream_keyword_info` and `clickstream_etv` fields.
*   **`include_serp_info`** (boolean, *implied control*): Must be set to `true` to receive detailed SERP item attributes in the payload.

#### Key Keyword Data Metrics
*   **`keyword_data`** (object): Payload container housing the analyzed search phrase and its corresponding operational metrics:
    *   **`keyword`** (string): The targeted search term returned.
    *   **`competition`** (float): Relational advertiser density index between `0` and `1`.
    *   **`keyword_difficulty`** (integer): Calculated page authority ranking index measuring difficulty from `0` to `100`.
*   **`intersection_result`** (object): Dynamic hash maps (keys labeled `1` to `20`) returning the exact SERP element structure found for each entered URL.

---

### Constraints

*   **URL Limit Range**: Supports a maximum of 20 URL domains/paths within the `pages` object per request.
*   **Status Codes**: Task-specific status codes must fall strictly within the range of `10000` to `60000`.
*   **Supported Parsing Types**: Although index datasets extract general positions, granular detail structures are only compiled for `'organic'`, `'paid'`, `'featured_snippet'`, and `'local_pack'` elements.
*   **Time Formats**: All update timestamps (`last_updated_time`, `previous_updated_time`) conform rigidly to the ISO-like UTC format: `yyyy-mm-dd hh-mm-ss +00:00`.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
