---
type: Concept
title: Backlinks - Timeseries new lost summary - Live
description: Documentation for Backlinks - Timeseries new lost summary - Live
resource: https://docs.dataforseo.com/v3/backlinks/timeseries_new_lost_summary/live
tags: [backlinks, timeseries_new_lost_summary, live]
timestamp: 2026-07-05T18:56:26.505Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

This endpoint retrieves historical statistics on the number of new and lost backlinks, referring domains, and referring main domains for a specified target domain within a defined time frame. The returned data is structured chronologically, making it ideal for building timeseries analytics and visualizations.

### Endpoint Details
* **Method & URL:** `POST https://api.dataforseo.com/v3/backlinks/timeseries_new_lost_summary/live`
* **Content-Type:** `application/json` (UTF-8)

### Key Parameters
* **`target`** *(string, Required)*: The domain to fetch data for, specified without `https://` or `www.` (e.g., `"forbes.com"`).
* **`date_from`** *(string, Optional)*: The start date of the time range in `"yyyy-mm-dd"` format (minimum value: `2019-01-30`).
* **`date_to`** *(string, Optional)*: The end date of the time range in `"yyyy-mm-dd"` format (defaults to the current date).
* **`group_range`** *(string, Optional)*: Time interval used to group results. Acceptable values: `day`, `week`, `month` (default), or `year`.
* **`include_subdomains`** *(boolean, Optional)*: If set to `true` (default), subdomains of the target will be included in the search.

### Constraints & Rate Limits
* **Maximum Concurrent Requests:** 30 simultaneous requests.
* **API Call Limit:** Up to 2,000 API calls per minute.
* **Payload Limit:** Accepts an array of objects representing a batch of tasks.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
