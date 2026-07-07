---
type: Concept
title: Appendix - Tasks fixed
description: Documentation for Appendix - Tasks fixed
resource: https://docs.dataforseo.com/v3/appendix/tasks_fixed
tags: [appendix, tasks_fixed]
timestamp: 2026-07-05T19:37:35.809Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

This endpoint retrieves a list of re-parsed search engine results page (SERP) task IDs that have not yet been collected. It is designed for workflows using the Standard method without a `postback_url`, allowing users to subsequently retrieve the corrected results using the corresponding "Task GET" endpoint at no additional cost.

---

### Important Parameters

*   **`path`** *(string, Required)*: A dynamic URL parameter specifying the search engine and search type (e.g., `google/organic`, `bing/organic`, `youtube/organic`).
*   **`id`** *(string, Output)*: The unique task identifier returned in the responses, formatted as a UUID.
*   **`date_fixed`** *(string, Output)*: The UTC timestamp showing when the task was successfully re-parsed and fixed.

---

### Constraints & Rate Limits

*   **Rate Limits**: Maximum of 20 API calls per minute.
*   **Retrieval Limits**: Each API call can fetch up to 1,000 tasks completed within the last 24 hours.
*   **Data Retention**: Tasks remain on the list until they are collected, up to a strict 24-hour expiration window after completion.
*   **Callback Exclusion**: Tasks will not appear on this list if a `postback_url` was specified, unless the server postback handshake failed (returning an HTTP status code outside of the `200`–`300` range).
