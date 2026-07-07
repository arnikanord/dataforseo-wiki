---
type: API Endpoint
title: Keywords data - Bing - Audience estimation - Task post
description: Documentation for Keywords data - Bing - Audience estimation - Task post
resource: https://docs.dataforseo.com/v3/keywords_data/bing/audience_estimation/task_post
tags: [keywords_data, bing, audience_estimation, task_post]
timestamp: 2026-07-05T18:22:25.517Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint allows users to set standard, off-line tasks to retrieve estimated audience sizes, suggested bids, budgets, and engagement metrics for Bing ad campaigns based on detailed targeting parameters. Designed for situations where real-time results are not strictly required, it processes batch tasks and returns unique task identifiers (`id`) to retrieve the completed data later.

---

### Key Constraints & Limits
* **Maximum Batch Size**: Up to 100 tasks per POST request (calls with more than 100 tasks will return error code `40006`).
* **Rate Limits**: Up to 2000 total API calls per minute.
* **Format & Timeout**: All payload data must be formatted in UTF-8 JSON. Specified pingback/postback servers must respond within 10 seconds to avoid timeout.
* **Parameter Ranges**: Bids must not exceed some values (max `1000` USD), and daily budgets are capped at `10000` USD.

---

### Important Parameters

#### Requirement Group (Exactly one of the following is required):
* `location_name` *(string)*: The full name of the target search engine location (e.g., `"London,England,United Kingdom"`).
* `location_code` *(integer)*: The exact search engine location code (e.g., `2840`).
* `location_coordinate` *(string)*: GPS coordinates formatted as `"latitude,longitude,radius"` (e.g., `"29.6821525,-82.4098881,100"`); targeting will apply to the corresponding country.

#### Demographics & Targeting (Optional):
* `age` *(array of strings)*: Target age ranges. Options include `"eighteen_to_twenty_four"`, `"twenty_five_to_thirty_four"`, `"thirty_five_to_forty_nine"`, `"fifty_to_sixty_four"`, `"sixty_five_and_above"`, `"thirteen_to_seventeen"`, `"zero_to_twelve"`, and `"unknown"`.
* `gender` *(array of strings)*: Targeted genders (e.g., `"male"`, `"female"`, `"unknown"`).
* `industry` *(array of integers)*: LinkedIn targeting industry profile IDs.
* `job_function` *(array of integers)*: LinkedIn targeting job function IDs.

#### Budget & Bidding (Optional):
* `bid` *(float)*: Expected bid value in USD (maximum: 1000).
* `daily_budget` *(float)*: Desired daily campaign budget in USD (maximum: 10000).

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
