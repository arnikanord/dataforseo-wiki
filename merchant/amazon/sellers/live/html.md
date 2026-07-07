---
type: Concept
title: Merchant - Amazon - Sellers - Live - Html
description: Documentation for Merchant - Amazon - Sellers - Live - Html
resource: https://docs.dataforseo.com/v3/merchant/amazon/sellers/live/html
tags: [merchant, amazon, sellers, live, html]
timestamp: 2026-07-05T19:03:56.005Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../../overview.md) · [merchant overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

# Live Amazon Sellers HTML API

This endpoint retrieves raw HTML results for Amazon seller pages based on a specific product's unique Amazon Standard Identification Number (ASIN). It allows users to scrape and process seller listing data in its native HTML format for customized parsing.

## Important Parameters

### Required Parameters
* **`asin`** (string): The unique product identifier on Amazon (e.g., `B085RFFC9Q`). You must retrieve this value beforehand using the Amazon Products endpoint.
* **Location** (Specify exactly one of the following):
  * `location_name` (string): The full name of the location (e.g., `London,England,United Kingdom`).
  * `location_code` (integer): The unique location code (e.g., `2840`).
  * `location_coordinate` (string): GPS coordinates formatted as `"latitude,longitude,radius"` (e.g., `53.476225,-2.243572,200`).
* **Language** (Specify exactly one of the following):
  * `language_name` (string): The full name of the language (e.g., `English (United States)`).
  * `language_code` (string): The language code (e.g., `en_US`).

### Optional Parameters
* **`se_domain`** (string): The custom search engine domain to query (e.g., `amazon.co.uk`, `amazon.com.au`). If omitted, it is selected automatically based on the provided location and language.
* **`tag`** (string): A user-defined task identifier string up to 255 characters used to match the request with the response.

---

## Constraints

* **Rate Limits:** A maximum of 2,000 API calls per minute is allowed.
* **Payload Restrictions:** Each Live API POST call can contain only **one** task object in the payload array.
* **Coordinate Rules:** When using `location_coordinate`, the latitude and longitude parameters support a maximum of 7 decimal digits, and the radius must be a minimum of `199.9`.

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](advanced.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
