---
type: API Endpoint
title: Merchant - Google - Reviews - Task post
description: Documentation for Merchant - Google - Reviews - Task post
resource: https://docs.dataforseo.com/v3/merchant/google/reviews/task_post
tags: [merchant, google, reviews, task_post]
timestamp: 2026-07-05T19:07:50.521Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [merchant overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint allows you to set up tasks to retrieve a comprehensive list of user reviews for specific products listed on Google Shopping. By specifying a unique product identifier, you can programmatically capture parsed review details and configure optional webhooks for real-time results delivery.

### Key Constraints & Limits
*   **Rate Limits:** Maximum of 2,000 API calls per minute, with a maximum of 100 tasks allowed per individual POST request.
*   **Parsing Depth:** The maximum depth is `8000` reviews.
*   **Billing/Costs:** Billing occurs in increments of 10 reviews; requesting `depth` values that are not multiples of 10 will round up to the next 10-review tier.
*   **Timeout:** Callback servers must respond to data delivery webhooks within 10 seconds, or the connection will timeout and the results will be moved to the "Tasks Ready" system.

### Important Parameters

#### Requester Parameters
*   `gid` *(string, Required)*: Global product identifier on Google Shopping (e.g., `4702526954592161872`). It is best practice to provide this along with `product_id` and `data_docid`.
*   `location_name` | `location_code` | `location_coordinate` *(Required)*: Must provide exactly one of these geographical identifiers to determine the local search context of the reviews.
*   `language_name` | `language_code` *(Required)*: Must provide exactly one of these locales for the desired review language.
*   `depth` *(integer, Optional)*: The number of reviews to parse. Defaults to `10`. It is strongly recommended to set this in multiples of 10.
*   `priority` *(integer, Optional)*: Execution tier. `1` for normal default priority, and `2` for paid high-priority execution.
*   `postback_url` *(string, Optional)*: Target endpoint where compressed (`gzip`) task JSON result structures are delivered upon task completion.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
