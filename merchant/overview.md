---
type: Concept
title: Merchant - Overview
description: Documentation for Merchant - Overview
resource: https://docs.dataforseo.com/v3/merchant/overview
tags: [merchant, overview]
timestamp: 2026-07-05T19:00:41.413Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Merchant API provides reliable e-commerce data from Google Shopping and Amazon, including prices, product details, sellers, and organic/paid search results. By emulating specific search engines, languages, and locations, it delivers highly accurate market intelligence and competitor analysis data via structured JSON (Advanced) or raw HTML formats.

### Important Parameters
* `language` (Required): Specifies the target language for the search results.
* `location` (Required): Details the geographic location to emulate for localized product and pricing data.
* `pingback_url` (Optional): An endpoint URL to receive a notification once the system finishes collecting the task data.
* `postback_url` (Optional): An endpoint URL where the API will automatically send the completed results using the specified function (`advanced` or `html`).
* `$shop_ad_aclk` (Required for Google Shopping Sellers Ad URL): A specific parameter passed directly in the GET URL to retrieve ad-related destination URLs.

### Constraints
* **Rate Limits:** A maximum of 2,000 combined POST and GET API calls per minute is allowed.
* **Payload Limits:** Each POST request can contain a maximum of 100 individual tasks.
* **Personalization:** Search history, user preferences, and personalized search factors are excluded from the emulated results.
* **Integration Model:** Supports only the Standard method, which requires making independent POST requests to queue tasks and GET requests to retrieve the results.

<!-- AUTO:child-links -->
## Pages in this section

- [amazon](amazon/overview.md)
- [google](google/overview.md)
<!-- /AUTO:child-links -->
