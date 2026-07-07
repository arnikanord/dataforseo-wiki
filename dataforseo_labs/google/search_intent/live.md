---
type: Concept
title: Dataforseo labs - Google - Search intent - Live
description: Documentation for Dataforseo labs - Google - Search intent - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/search_intent/live
tags: [dataforseo_labs, google, search_intent, live]
timestamp: 2026-07-05T18:38:10.620Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint provides search intent data and probability scores for up to 1,000 specified keywords per task. It classifies keywords into `informational`, `navigational`, `commercial`, or `transactional` intents using machine learning models trained on keyword and search results data.

### Request Endpoint
`POST https://api.dataforseo.com/v3/dataforseo_labs/google/search_intent/live`

### Key Request Parameters
*   **`keywords`** (*array of strings*, Required): Maximum of 1,000 target keywords per task. Keywords are automatically converted to lowercase.
*   **`language_name`** (*string*, Required if `language_code` is not set): Full name of the language (e.g., `"English"`, `"Spanish"`).
*   **`language_code`** (*string*, Required if `language_name` is not set): Two-letter language code (e.g., `"en"`, `"es"`).
*   **`tag`** (*string*, Optional): User-defined task identifier with a 255-character limit.

### Constraints & Limitations
*   **Rate Limits:** Up to 2,000 API calls per minute.
*   **Concurrency:** Maximum of 30 simultaneous requests.
*   **Supported Languages:** Limited only to the 40+ specified languages listed in the documentation (e.g., Arabic, English, German, French, Spanish, Ukrainian).
*   **Payload Format:** Must be sent as a JSON-encoded array in UTF-8.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
