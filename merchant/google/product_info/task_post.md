---
type: API Endpoint
title: Merchant - Google - Product info - Task post
description: Documentation for Merchant - Google - Product info - Task post
resource: https://docs.dataforseo.com/v3/merchant/google/product_info/task_post
tags: [merchant, google, product_info, task_post]
timestamp: 2026-07-05T19:07:05.521Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [merchant overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint allows users to retrieve detailed data for a specific product listed on Google Shopping, such as descriptions, images, variations, and seller details. By submitting a configuration payload with product and location criteria, users can schedule tasks to asynchronously gather structured merchant intelligence.

### Important Parameters

#### Product Identifiers (At least one is required)
*   `product_id` (string): The unique product identifier on Google Shopping (e.g., `4485466949985702538`).
*   `data_docid` (string): The unique identifier of the SERP data element (e.g., `13071766526042404278`).
*   `gid` (string): The global product identifier on Google Shopping (e.g., `4702526954592161872`).

#### Location Parameters (At least one is required)
*   `location_name` (string): Full name of the target location (e.g., `London,England,United Kingdom`).
*   `location_code` (integer): Google Shopping location code (e.g., `2840`).
*   `location_coordinate` (string): GPS coordinates formatted as `latitude,longitude,radius` (e.g., `53.476225,-2.243572,200`).

#### Language Parameters (At least one is required)
*   `language_name` (string): Full name of the target language (e.g., `English`).
*   `language_code` (string): Code of the target language (e.g., `en`).

#### Optional Configurations
*   `priority` (integer): Task execution priority. `1` (normal, default) or `2` (high execution speed, carries an extra charge).
*   `postback_url` / `pingback_url` (string): Webhook URLs for delivering completed task results or notifications.

---

### Constraints
*   **Request Format:** All payload data must be sent in JSON format with UTF-8 encoding using the `POST` method.
*   **Rate Limits:** Users can send up to 2,000 API calls per minute.
*   **Batch Size:** Each POST request can contain a maximum of 100 tasks within the primary task array. Tasks exceeding this limit return error code `40006`.
*   **Connection Timeout:** External servers hosting pingbacks or postbacks must respond within 10 seconds, or the connection will timeout and the task will be sent to the "Tasks Ready" list.

<!-- AUTO:sibling-links -->
## Related methods

- [task get · advanced](task_get/advanced.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
