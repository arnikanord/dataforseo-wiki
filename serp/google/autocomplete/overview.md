---
type: Concept
title: Serp - Google - Autocomplete - Overview
description: Documentation for Serp - Google - Autocomplete - Overview
resource: https://docs.dataforseo.com/v3/serp/google/autocomplete/overview
tags: [serp, google, autocomplete, overview]
timestamp: 2026-07-05T17:27:11.120Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Autocomplete API delivers real-time keyword suggestions based on search queries directly from Google's search bar. It allows users to retrieve highly relevant suggestions tailored to specific locations and languages while completely ignoring personalized search history and preferences.

### Important Parameters
*   **`keyword`** *(Required)*: The search query for which you want to retrieve autocomplete suggestions.
*   **`location` / `location_code`** *(Optional)*: The specific geographical location to tailor the search suggestions.
*   **`language` / `language_code`** *(Optional)*: The language code to filter the autocomplete results.
*   **`cursor_pointer`** *(Optional)*: A parameter used to define the position of the cursor in the search query. 
*   **`client`** *(Optional)*: Specifies the client parameter to mimic specific browser or search behaviors.
*   **`postback_url` / `pingback_url`** *(Optional)*: Endpoints to receive notifications or final payloads automatically upon task completion (for the Standard method).

### Constraints
*   **Rate Limits**: A maximum of 2,000 combined POST and GET API calls per minute is permitted.
*   **Batch Limits**: Each POST request can contain a maximum of 100 tasks.
*   **Method Restrictions**: The Live method returns instant results but costs more, whereas the Standard method is cheaper but requires handling asynchronous task creation (POST) and retrieval (GET).

<!-- AUTO:child-links -->
## Pages in this section

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
