---
type: Concept
title: Dataforseo labs - Amazon - Bulk search volume - Live
description: Documentation for Dataforseo labs - Amazon - Bulk search volume - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/amazon/bulk_search_volume/live
tags: [dataforseo_labs, amazon, bulk_search_volume, live]
timestamp: 2026-07-05T18:43:55.635Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves approximate monthly Amazon search volume data for up to 1,000 target keywords in a single request. Results are tailored to specific geographical locations and languages predefined in the data payload.

### Endpoint Details
* **Method:** `POST`
* **URL:** `https://api.dataforseo.com/v3/dataforseo_labs/amazon/bulk_search_volume/live`
* **Content-Type:** `application/json`

### Important Parameters

#### Request Body (Required)
* **`keywords`** (*array of strings*, Required): An array of target keywords (maximum 1,000) encoded in UTF-8. Keywords are automatically converted to lowercase.
* **`location_name`** (*string*, Required if `location_code` is not set): The full name of the target country (e.g., `"United States"`).
* **`location_code`** (*integer*, Required if `location_name` is not set): The unique code representing the target country (e.g., `2840`).
* **`language_name`** (*string*, Required if `language_code` is not set): The full name of the target language (e.g., `"English"`).
* **`language_code`** (*string*, Required if `language_name` is not set): The 2-letter language code (e.g., `"en"`).
* **`tag`** (*string*, Optional): A custom task identifier used to match requests with responses (maximum 255 characters).

### Key Constraints
* **Rate Limits:** Maximum of 2,000 API calls per minute and up to 30 simultaneous requests.
* **Key Terms Limit:** A maximum of 1,000 keywords can be submitted per individual request.
* **Regional Availability:** The endpoint supports a restricted set of geographical markets including but not limited to the US, UK, Canada, Germany, India, and Australia.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
