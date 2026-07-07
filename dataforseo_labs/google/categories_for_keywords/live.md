---
type: Concept
title: Dataforseo labs - Google - Categories for keywords - Live
description: Documentation for Dataforseo labs - Google - Categories for keywords - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/categories_for_keywords/live
tags: [dataforseo_labs, google, categories_for_keywords, live]
timestamp: 2026-07-05T18:39:10.613Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Categories for Keywords API

This endpoint returns Google product and service categories associated with a list of specified keywords. It helps SEO professionals map keywords to predefined Google classification taxonomies in real-time.

#### Endpoint
* **Method:** `POST`
* **URL:** `https://api.dataforseo.com/v3/dataforseo_labs/google/categories_for_keywords/live`

#### Critical Request Parameters

| Parameter | Type | Required | Description / Constraints |
| :--- | :--- | :--- | :--- |
| `keywords` | Array | **Yes** | Array of target keywords (maximum 1,000 per request). Converted internally to lowercase. |
| `language_code` | String | **Conditional** | Required if `language_name` is empty. 2-letter language code (e.g., `en`). |
| `language_name` | String | **Conditional** | Required if `language_code` is empty. Full name of the language (e.g., `English`). |
| `tag` | String | No | Optional custom task identifier (maximum 255 characters). |

#### Constraints & Rate Limits
* **Format:** Payload must be sent in a JSON-encoded array (UTF-8).
* **Rate Limits:** Maximum of 2,000 API calls per minute and up to 30 simultaneous requests.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
