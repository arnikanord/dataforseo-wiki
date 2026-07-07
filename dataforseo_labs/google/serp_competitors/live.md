---
type: Concept
title: Dataforseo labs - Google - Serp competitors - Live
description: Documentation for Dataforseo labs - Google - Serp competitors - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/serp_competitors/live
tags: [dataforseo_labs, google, serp_competitors, live]
timestamp: 2026-07-05T18:33:06.837Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint provides a list of domains ranking for your specified target keywords along with detailed metrics such as SERP rankings, visibility, calculated rating, and estimated traffic volume. It helps you analyze actual search competitor performance in specified geo-locations and languages.

### Core Parameters & Constraints

*   `keywords` (Array of Strings, **Required**): The list of search terms (maximum of **200 keywords**) to base the results on.
*   `location_name` or `location_code` (String/Integer, **Required**): The target geographical location. You must provide one of these parameters.
*   `language_name` or `language_code` (String, **Required**): The target search language. You must provide one of these parameters.
*   `limit` (Integer, Optional): Limits the number of returned competitive domains. Defaults to `100`; maximum allowed value is `1000`.
*   `filters` (Array, Optional): Narrow results using up to **8 custom filters** linked by `and`/`or` logic operators.
*   `order_by` (Array of Strings, Optional): Set up to **3 sorting rules** (e.g., `["avg_position,asc"]`). Defaults to `["rating,desc"]`.
*   **Rate Limits**: Maximum of 2,000 API calls per minute, with a limit of 30 simultaneous requests.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
