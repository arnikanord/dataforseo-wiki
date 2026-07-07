---
type: API Endpoint
title: Merchant - Google - Sellers - Task post
description: Documentation for Merchant - Google - Sellers - Task post
resource: https://docs.dataforseo.com/v3/merchant/google/sellers/task_post
tags: [merchant, google, sellers, task_post]
timestamp: 2026-07-05T19:06:20.609Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [merchant overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

The Google Shopping Sellers endpoint allows you to retrieve a list of the top 10 sellers listing a specific product on Google Shopping, complete with pricing, shipment, and promotional details. The retrieved data is highly specific to your chosen location and language configurations.

### Important Parameters

*   **Product Identifiers (At least one is required):**
    *   `product_id` *(string)*: Unique product identifier on Google Shopping (e.g., `"4485466949985702538"`).
    *   `data_docid` *(string)*: Unique identifier of the SERP data element (e.g., `"13071766526042404278"`).
    *   `gid` *(string)*: Global product identifier on Google Shopping (e.g., `"4702526954592161872"`).
*   **Location Parameters (At least one is required):**
    *   `location_name` *(string)*: Full name of the location (e.g., `"London,England,United Kingdom"`).
    *   `location_code` *(integer)*: Unique location code (e.g., `2840`).
    *   `location_coordinate` *(string)*: GPS coordinates formatted as `"latitude,longitude,radius"`.
*   **Language Parameters (At least one is required):**
    *   `language_name` *(string)*: Full name of the language (e.g., `"English"`).
    *   `language_code` *(string)*: Search language code (e.g., `"en"`).
*   **Optional Configurations:**
    *   `priority` *(integer)*: Task execution speed (Default: `1` for normal, `2` for high).
    *   `depth` *(integer)*: Parsing depth limit for Google Shopping SERP results (Default: `10`, Max: `200`).
    *   `get_shops_on_google` *(boolean)*: If set to `true`, limits results to shops supporting direct purchase on Google (Note: doubles the task cost).
    *   `postback_url` / `pingback_url` *(string)*: Callback endpoints for automated task result delivery.

### Constraints

*   **Payload Limits:** A maximum of 2,000 API calls can be sent per minute, with each POST request limited to a maximum of 100 tasks. Exceeding this 100-task limit returns a `40006` error.
*   **Callback Timeout:** If using custom server callbacks (`postback_url` or `pingback_url`), your receiving server must respond within 10 seconds or the connection will be aborted via timeout.
*   **Billing/Cost:** Accounts are charged per task set, and billing is calculated per SERP containing up to 10 results. High priority, high parsing depth exceeding 10 results, or setting `get_shops_on_google` to `true` may incur additional charges.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
