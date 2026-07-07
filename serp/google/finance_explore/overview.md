---
type: Concept
title: Serp - Google - Finance explore - Overview
description: Documentation for Serp - Google - Finance explore - Overview
resource: https://docs.dataforseo.com/v3/serp/google/finance_explore/overview
tags: [serp, google, finance_explore, overview]
timestamp: 2026-07-05T17:34:21.537Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Finance Explore SERP API extracts real-time financial trends, stock prices, and market news directly from the 'Explore' tab of Google Finance. It accurately simulates specific locations and languages, delivering results via real-time (Live) or more cost-effective queued (Standard) execution methods.

### Important Parameters
* **`language` / `location`** (Required): Specifies the target language and location settings to ensure highly accurate, localized search engine results.
* **`pingback_url` / `postback_url`** (Optional): Callback URLs used in the Standard method to notify your system or deliver results automatically upon task completion.  
* **`function`** (Required for postbacks): Defines the preferred data format, accepting either `advanced` (structured JSON) or `html` (raw page source).

### Constraints
* **Rate Limits**: A maximum of 2,000 combined POST and GET API calls per minute is allowed.
* **Payload Limits**: Each POST request can contain a maximum of 100 individual tasks.
* **Personalization**: User-specific search history, preferences, and personalized factors are excluded from the retrieved SERP data.

<!-- AUTO:child-links -->
## Pages in this section

- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [live](live/index.md)
- [task get](task_get/index.md)
<!-- /AUTO:child-links -->
