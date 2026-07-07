---
type: API Endpoint
title: Serp - Google - Autocomplete - Task post
description: Documentation for Serp - Google - Autocomplete - Task post
resource: https://docs.dataforseo.com/v3/serp/google/autocomplete/task_post
tags: [serp, google, autocomplete, task_post]
timestamp: 2026-07-05T17:27:30.525Z
---
<!-- AUTO:breadcrumbs -->
Up: [autocomplete overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint allows you to programmatically submit tasks to retrieve real-time Google Autocomplete suggestions for specified keywords. Users can customize search criteria by defining the geographical location, language, and precise desktop or mobile cursor positions within the search query.

### Important Parameters

*   `keyword` (string, **Required**): The search term (up to 700 characters) for which you want to retrieve autocomplete suggestions.
*   `location_code` (integer, **Required** if `location_name` is omitted): The unique numerical code representing the target geographic location.
*   `language_code` (string, **Required** if `language_name` is omitted): The two-letter code (e.g., `en`) representing the search engine language.
*   `cursor_pointer` (integer, Optional): The horizontal character index representing where the cursor sits in the search bar, which alters the returned suggestions.
*   `client` (string, Optional): The browser or application interface used to fetch results (e.g., `chrome`, `safari`, `firefox`, `youtube`).
*   `postback_url` / `pingback_url` (string, Optional): Webhook URLs for receiving task completion notifications or the payload results automatically.

### Constraints

*   **Payload Limits:** A maximum of 100 tasks can be sent per single POST request.
*   **Rate Limits:** Up to 2,000 overall API calls can be executed per minute.
*   **Character Limits:** The `keyword` property is capped at a maximum of 700 characters click-count tracking.
*   **Server Timeout:** If using postback/pingback URLs, your destination server must respond within 10 seconds or the connection will abort.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
