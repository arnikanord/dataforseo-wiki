---
type: API Endpoint
title: On page - Lighthouse - Task post
description: Documentation for On page - Lighthouse - Task post
resource: https://docs.dataforseo.com/v3/on_page/lighthouse/task_post
tags: [on_page, lighthouse, task_post]
timestamp: 2026-07-05T18:51:40.418Z
---
<!-- AUTO:breadcrumbs -->
Up: [lighthouse overview](overview.md) · [on page overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

The OnPage Lighthouse API enables users to queue and schedule webpage quality audits based on Google's open-source Lighthouse engine. It supports comprehensive audits for performance, accessibility, SEO, and best practices across both mobile and desktop environments.

### Important Parameters

#### Request Parameters
*   `url` (string, **Required**): The absolute target URL (including `http://` or `https://`) of the page to audit.
*   `for_mobile` (boolean, Optional): Enables mobile device/screen emulation if set to `true`. Default is `false` (desktop).
*   `categories` (array, Optional): Audit categories to run. Allowed values: `seo`, `performance`, `best_practices`, `accessibility`.
*   `audits` (array, Optional): Specific individual Lighthouse audits to execute.
*   `browser_network_throttling_method` (string, Optional): Defines network throttling behavior. Allowed values: `simulate`, `devtools`, `provided`. 
*   `browser_cpu_throttling_multiplier` (float, **Required if `browser_network_throttling_method` is `devtools`**): Simulation multiplier. Allowed range: `1` to `4`.
*   `browser_network_throttling` (string, **Required if `browser_network_throttling_method` is `devtools`**): Simulates connection profiles. Allowed values: `no_throttling`, `fast_4g`, `slow_4g`, `regular_3g`, `pc`.
*   `pingback_url` (string, Optional): Webhook URL for asynchronous task completion notifications.

### Constraints
*   **Request Limit**: Up to 2,000 API calls per minute total.
*   **Payload Size**: Maximum of 100 tasks per individual POST request (excess tasks will fail with error `40006`).
*   **Pingback Timeout**: The receiving pingback server must respond within 10 seconds, or the connection will timeout.
*   **Screen Dimensions**: Custom browser screen width (`browser_screen_width`) and height (`browser_screen_height`) must be integers between `240` and `9999`.
*   **Scale Factor**: `browser_screen_scale_factor` must reside within the range of `0.5` to `3`.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · json](live/json.md)
- [task get · json](task_get/json.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
