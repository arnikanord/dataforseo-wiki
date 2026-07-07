---
type: Concept
title: Dataforseo labs - Google - Historical bulk traffic estimation - Live
description: Documentation for Dataforseo labs - Google - Historical bulk traffic estimation - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/historical_bulk_traffic_estimation/live
tags: [dataforseo_labs, google, historical_bulk_traffic_estimation, live]
timestamp: 2026-07-05T18:36:05.913Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Historical Bulk Traffic Estimation API

This endpoint retrieves historical monthly traffic volume estimations for up to 1,000 domains or subdomains within a specified time range starting from October 2020. It provides breakdown metrics for organic and paid search, featured snippets, and local pack results based on CTR and keyword search volumes.

#### Important Parameters

* **`targets`** (array of strings, *required*): Specify up to 1,000 domains or subdomains (without `https://` and `www.`).
* **`location_name` / `location_code`** (string/integer, *optional*): Filter results by location (e.g., `"United Kingdom"` or `2840`); omit to retrieve worldwide data.
* **`language_name` / `language_code`** (string, *optional*): Filter results by language (e.g., `"English"` or `"en"`).
* **`date_from` / `date_to`** (string, *optional*): Set the date range formatted as `"yyyy-mm-dd"`. `date_from` cannot be earlier than `2020-10-01`.
* **`item_types`** (array of strings, *optional*): Specify search engines results types to include. Supported values: `organic`, `paid`, `featured_snippet`, `local_pack` (Default: `["organic", "paid"]`).

#### Constraints

* **Rate Limits**: Maximum 2,000 API calls per minute and a maximum of 30 simultaneous requests.
* **Payload Structure**: Data must be submitted in JSON format (UTF-8) wrapped in a task array.
* **Target Count**: A maximum of 1,000 targets can be requested per single task.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
