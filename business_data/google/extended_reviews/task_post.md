---
type: API Endpoint
title: Business data - Google - Extended reviews - Task post
description: Documentation for Business data - Google - Extended reviews - Task post
resource: https://docs.dataforseo.com/v3/business_data/google/extended_reviews/task_post
tags: [business_data, google, extended_reviews, task_post]
timestamp: 2026-07-05T19:26:26.322Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This endpoint allows you to set up tasks to retrieve reviews from the "Reviews" element of Google SERPs, compiling feedback from Google users alongside external platforms like TripAdvisor, Yelp, and Trustpilot. The returned results are tailored specifically to your chosen target location and language parameters.

### Endpoint
*   **Method:** `POST`
*   **URL:** `https://api.dataforseo.com/v3/business_data/google/extended_reviews/task_post`

### Important Parameters

#### Business Identification (At least one is required)
*   **`keyword`** (string): The name of the local establishment (up to 700 characters). *Note: Using this field charges 3x the standard rate.*
*   **`cid`** (string): The unique Google-defined ID of the business entity. *Note: Using this field charges 2x the standard rate.*
*   **`place_id`** (string): The unique Google Maps identifier for the business. *Note: Using this field charges 2x the standard rate.*

#### Location & Language (One identifier for each is required)
*   **`location_name`** / **`location_code`** / **`location_coordinate`** (string/integer): Specifies the target location for the query. Coordinates must use the `"latitude,longitude,radius"` format.
*   **`language_name`** / **`language_code`** (string): The language of the search engine results.

#### Settings & Webhooks
*   **`depth`** (integer, optional): Number of reviews to parse. Defaults to `20`; max value is `1000`.
*   **`priority`** (integer, optional): Task execution priority. `1` for normal (default), `2` for high priority (additional charges apply).
*   **`postback_url`** (string, optional): Gzip-compressed POST delivery endpoint for task results upon completion.
*   **`pingback_url`** (string, optional): GET notification endpoint that triggers once the task is complete.

---

### Constraints
*   **Batch Limit:** Each POST request can contain a maximum of **100 tasks**. Requests exceeding this limit return error code `40006`.
*   **Rate Limit:** Up to **2,000 API calls** per minute.
*   **Billing Increment:** Billing is calculated in increments of up to **20 reviews** returned in the `items` array (e.g., a setting of `"depth": 21` is billed as 40 reviews). 
*   **Timeout:** External servers of specified `postback_url`/`pingback_url` destinations must respond within **10 seconds** to avoid timeout disconnections.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
