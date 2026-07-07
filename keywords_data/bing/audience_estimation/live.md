---
type: Concept
title: Keywords data - Bing - Audience estimation - Live
description: Documentation for Keywords data - Bing - Audience estimation - Live
resource: https://docs.dataforseo.com/v3/keywords_data/bing/audience_estimation/live
tags: [keywords_data, bing, audience_estimation, live]
timestamp: 2026-07-05T18:23:04.123Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Bing Ads Audience Estimation Live API

This live endpoint provides real-time estimated audience size, campaign budgets, suggested bids, and estimated engagement metrics (such as clicks, impressions, and CTR) for Bing ad campaigns based on target criteria. Requests and responses are processed instantly in JSON format, without the need for separate POST and GET requests.

#### Important Constraints
* **Rate Limit:** Maximum of 2,000 API calls per minute.
* **Location Targeting:** You **must** provide exactly one location identifier: `location_name`, `location_code`, or `location_coordinate`.
* **Budget & Bid Limits:** The maximum allowable value for `bid` is 1,000 USD, and the maximum for `daily_budget` is 10,000 USD.

#### Key Parameters

| Field Name | Type | Key Constraints / Description |
| :--- | :--- | :--- |
| `location_name` | string | Full name of search engine location (e.g., `London,England,United Kingdom`). Required if other location fields are omitted. |
| `location_code` | integer | Search engine location code (e.g., `2840`). Required if other location fields are omitted. |
| `location_coordinate` | string | GPS coordinates formatted as `"latitude,longitude,radius (in km)"`. Required if other location fields are omitted. |
| `age` | array | Targeted age ranges. Allowed values: `thirteen_to_seventeen`, `eighteen_to_twenty_four`, `twenty_five_to_thirty_four`, `thirty_five_to_forty_nine`, `fifty_to_sixty_four`, `sixty_five_and_above`, `zero_to_twelve`, `unknown`. |
| `gender` | array | Targeted genders. Allowed values: `male`, `female`, `unknown`. |
| `bid` | float | Desired bid in USD. Maximum value: `1000`. |
| `daily_budget` | float | Daily campaign budget in USD. Maximum value: `10000`. |
| `industry` | array | Target LinkedIn profile industries. Values must contain `industry_id` integers. |
| `job_function` | array | Target LinkedIn profile job functions. Values must contain `job_function_id` integers. |

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
