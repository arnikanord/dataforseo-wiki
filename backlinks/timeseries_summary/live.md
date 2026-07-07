---
type: Concept
title: Backlinks - Timeseries summary - Live
description: Documentation for Backlinks - Timeseries summary - Live
resource: https://docs.dataforseo.com/v3/backlinks/timeseries_summary/live
tags: [backlinks, timeseries_summary, live]
timestamp: 2026-07-05T18:56:10.724Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Backlinks Timeseries Summary API

This endpoint provides a historical overview of backlink metrics for a target domain grouped by customizable time intervals (day, week, month, or year). It is designed to help you construct historical, time-series visualizations of link-building progress dating back to January 30, 2019.

*   **Endpoint:** `POST https://api.dataforseo.com/v3/backlinks/timeseries_summary/live`
*   **Payload Format:** JSON Array (supports up to 2,000 API calls per minute; maximum 30 concurrent requests)

#### Important Parameters & Constraints

*   **`target`** (string, *Required*): The domain name to analyze (must omit `https://` and `www.`, e.g., `"dataforseo.com"`).
*   **`date_from`** (string, *Optional*): Starting date in `"yyyy-mm-dd"` format. Minimum allowed date is `2019-01-30`.
*   **`date_to`** (string, *Optional*): Ending date in `"yyyy-mm-dd"` format (defaults to the current date). Must be equal to or greater than `date_from`.
*   **`group_range`** (string, *Optional*): Time range bucket used to aggregate results. Accepted values: `day`, `week`, `month` (default), or `year`.
*   **`include_subdomains`** (boolean, *Optional*): Determines if the target domain's subdomains are included in the statistics. Defaults to `true`.
*   **`rank_scale`** (string, *Optional*): Defines the grading scale for rank-related metrics. Accepted values: `one_hundred` (0–100) or `one_thousand` (0–1000, default).

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
