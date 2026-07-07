---
type: API Endpoint
title: Keywords data - Bing - Keyword suggestions for url - Task post
description: Documentation for Keywords data - Bing - Keyword suggestions for url - Task post
resource: https://docs.dataforseo.com/v3/keywords_data/bing/keyword_suggestions_for_url/task_post
tags: [keywords_data, bing, keyword_suggestions_for_url, task_post]
timestamp: 2026-07-05T18:21:07.111Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Keyword Suggestions For URL (Bing Ads)

This API endpoint registers standard asynchronous tasks to retrieve keyword suggestions based on the content of a specified webpage. It helps analyze web pages to return lists of highly relevant keyword ideas matched with user search intent probabilities.

#### **Important Parameters**

*   `target` (string, **Required**): The target URL of the webpage to scan for key terms. Maximum length is 2000 characters.
*   `language_name` (string, **Conditional**): Full name of the search engine language (e.g., `English`). Required if `language_code` is not set.
*   `language_code` (string, **Conditional**): Search engine language code (e.g., `en`). Required if `language_name` is not set.
*   `exclude_brands` (boolean, Optional): Toggles whether to exclude branded search terms from the generated list.

#### **Constraints**

*   **Format:** All request data payload must be JSON-formatted (UTF-8).
*   **Request Limits:** Max 2,000 API calls per minute; each POST call can contain a maximum of 100 tasks within the payload array. Exceeding 100 tasks per call triggers a `40006` error.
*   **Timeout & Postbacks:** If configured for webhooks (`postback_url` / `pingback_url`), receiving servers must respond within 10 seconds to avoid connection timeout and automated transfer to the ready-tasks queue.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
