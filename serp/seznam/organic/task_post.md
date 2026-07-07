---
type: API Endpoint
title: Serp - Seznam - Organic - Task post
description: Documentation for Serp - Seznam - Organic - Task post
resource: https://docs.dataforseo.com/v3/serp/seznam/organic/task_post
tags: [serp, seznam, organic, task_post]
timestamp: 2026-07-05T17:54:10.623Z
---
<!-- AUTO:breadcrumbs -->
Up: [seznam overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Seznam Organic SERP API

The Seznam Organic SERP API allows you to programmatically schedule tasks to retrieve the top 10 search engine results from Seznam, the popular Czech Republic search engine. Designed for the local Czech market, the API utilizes priority-based task queues and delivers parsed results asynchronously via unique task IDs, pingbacks, or postbacks.

---

## Important Constraints

- **Request Limit:** Maximum of 2,000 API calls per minute.
- **Payload Limit:** No more than 100 tasks per individual JSON POST request; exceeding this threshold returns error `40006`.
- **Keyword Constraint:** The `keyword` parameter is strictly limited to a maximum of 700 characters.
- **Target Limit:** The `stop_crawl_on_match` array is limited to a maximum of 10 target objects.
- **Timing:** Notification and webhook targets (`postback_url` and `pingback_url`) must respond within 10 seconds to avoid connection timeouts.

---

## Key Parameters

### Required Parameters
*You must provide either the direct `url` of the query OR a combination of `keyword` + Location + Language.*

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `keyword` | string | The search query keyword (up to 700 characters). Special characters must be URL-encoded (e.g., `%25` for `%`, `%2B` for `+`). |
| `location_name` | string | Full name of the search engine location (e.g., `"Czechia"`). *Required if `location_code` is not set.* |
| `location_code` | integer | Search engine location code (e.g., `2203`). *Required if `location_name` is not set.* |
| `language_name` | string | Full name of the search language (e.g., `"Czech"`). *Required if `language_code` is not set.* |
| `language_code` | string | Search engine language code (e.g., `"cs"`). *Required if `language_name` is not set.* |
| `url` | string | Direct URL of the search query containing pre-configured search parameters. |

### Optional Configuration & Webhook Parameters

| Parameter | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `priority` | integer | `1` | Task priority. `1` = Normal, `2` = High (additional charges apply). |
| `depth` | integer | `10` | Number of results to parse from the SERP. Maximum value is `500`. |
| `device` | string | `"desktop"` | Device target. Accepted values: `"desktop"`, `"mobile"`. |
| `os` | string | `"windows"`/`"android"` | Device operating system matching the specified device. Options: `"windows"`, `"macos"`, `"android"`, `"ios"`. |
| `calculate_rectangles`| boolean | `false` | If set to `true`, calculates pixel rankings for advanced SERP elements (doubles task cost). |
| `stop_crawl_on_match` | array | *None* | Array of up to 10 objects containing `match_type` and `match_value` to halt the crawl early. |
| `postback_url` | string | *None* | URL where the API will send a `gzip` compressed POST payload containing the results once completed. |
| `postback_data` | string | *None* | Specifies format type if `postback_url` is used. Accepted values: `"regular"`, `"advanced"`, `"html"`. *Required if `postback_url` is set.* |
| `pingback_url` | string | *None* | GET endpoint URL accessed by the API to notify you once task processing has completed. |

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [task get · regular](task_get/regular.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
