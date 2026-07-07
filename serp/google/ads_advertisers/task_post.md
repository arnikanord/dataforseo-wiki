---
type: API Endpoint
title: Serp - Google - Ads advertisers - Task post
description: Documentation for Serp - Google - Ads advertisers - Task post
resource: https://docs.dataforseo.com/v3/serp/google/ads_advertisers/task_post
tags: [serp, google, ads_advertisers, task_post]
timestamp: 2026-07-05T17:31:45.808Z
---
<!-- AUTO:breadcrumbs -->
Up: [ads advertisers overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Ads Advertisers SERP API

The Google Ads Advertisers SERP API allows you to retrieve top search results for advertisers running Google Ads campaigns based on the Google Ads Transparency platform. By submitting keywords and location criteria, this API creates tasks to programmatically fetch advertiser data in normal or high priority modes.

---

### Key Constraints & Limits

*   **Payload Volume:** Up to **2,000 API calls per minute**, with a maximum of **100 tasks per POST request** (requests containing more than 100 tasks will return error `40006`).
*   **Keyword Restrictions:** The `keyword` field is **required** and has a limit of **700 characters**.
*   **Callback Limits:** If using a `pingback_url` or `postback_url` and your server does not respond within **10 seconds**, the connection times out and the task is moved to the 'Tasks Ready' queue.

---

### Important Parameters

#### Requred Parameters
*   **`keyword`** *(string)*: The target search term. URL encoding rules apply: space characters are represented as `+` or decoded from `%20`; encode literal `%` symbols as `%25` and literal `+` symbols as `%2B`.
*   **`postback_data`** *(string)*: Required only if `postback_url` is defined. Must be set to `advanced`.

#### Optional Configuration Parameters
*   **`priority`** *(integer)*: Task execution speed priority. `1` = Normal (default), `2` = High (associated with higher cost).
*   **`location_code`** *(integer)*: Search engine location code (e.g., `2840` for US). If omitted, search defaults across all available locations. Mutually exclusive with `location_name` and `location_coordinate`.
*   **`location_name`** *(string)*: Full search engine physical location name (e.g., `London,England,United Kingdom`). Mutually exclusive with `location_code` and `location_coordinate`.
*   **`location_coordinate`** *(string)*: GPS coordinates formatted as latitude/longitude (e.g., `52.6178549,-155.352142`). Mutually exclusive with `location_code` and `location_name`.
*   **`postback_url`** *(string)*: Fully qualified destination URL where the compressed (gzipped) JSON task results will be posted immediately upon completion.
*   **`pingback_url`** *(string)*: Destination URL that receives an instant GET request ping notification as soon as the task completes.
*   **`tag`** *(string)*: Custom identifier metadata string returned inside the task response (maximum 255 characters).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
