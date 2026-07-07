---
type: Concept
title: Merchant - Amazon - Sellers - Live - Advanced
description: Documentation for Merchant - Amazon - Sellers - Live - Advanced
resource: https://docs.dataforseo.com/v3/merchant/amazon/sellers/live/advanced
tags: [merchant, amazon, sellers, live, advanced]
timestamp: 2026-07-05T19:03:46.612Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../../overview.md) · [merchant overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Live Amazon Sellers Advanced API

This endpoint retrieves a real-time list of sellers for a specified Amazon product, segmented by product condition, pricing, shipment, and rating details. Results are highly customizable to specific geographical locations and language settings.

## Important Parameters

* **`asin`** (string) – **Required**. The unique Amazon Standard Identification Number of the target product (e.g., `B085RFFC9Q`). 
* **`location_name`** / **`location_code`** / **`location_coordinate`** – **Required** (must specify exactly one). Sets the physical location for the query.
* **`language_name`** / **`language_code`** – **Required** (must specify exactly one). Sets the language for the regional search.
* **`se_domain`** (string) – Optional. Specifies a custom Amazon marketplace domain (e.g., `amazon.co.uk`, `amazon.com.au`, `amazon.de`).
* **`tag`** (string) – Optional. A custom task identifier limited to 255 characters.

## Constraints

* All POST data must be sent strictly in JSON format (UTF-8 encoded).
* The API has an execution rate limit of up to 2000 API calls per minute.
* Each Live SERP API call is restricted to contain exactly one task at a time.

<!-- AUTO:sibling-links -->
## Related methods

- [live · html](html.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
