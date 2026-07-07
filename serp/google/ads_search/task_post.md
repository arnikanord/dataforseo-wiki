---
type: API Endpoint
title: Serp - Google - Ads search - Task post
description: Documentation for Serp - Google - Ads search - Task post
resource: https://docs.dataforseo.com/v3/serp/google/ads_search/task_post
tags: [serp, google, ads_search, task_post]
timestamp: 2026-07-05T17:33:10.617Z
---
<!-- AUTO:breadcrumbs -->
Up: [ads search overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Ads Search SERP Tasks API

The Google Ads Search SERP API provides detailed search engine results containing promotional advertisements run by advertisers, sourced directly from the Google Ads Transparency platform. It allows users to track and analyze competitive digital advertising footprints across multiple platform formats, locations, and historical dates dating back to May 2018.

---

### Important Constraints
*   **Request Limits:** You can send up to 2,000 API calls per minute, with each POST payload containing a maximum of 100 individual tasks.
*   **Required Fields:** You must specify either `advertiser_ids` (maximum of 25) or a `target` domain name to run the task successfully. 
*   **Pricing & Depth Billing:** Accounts are billed per SERP containing up to 40 results. The maximum depth limit is 700 results, and setting depth above 40 can lead to additional query charges.
*   **Callbacks:** If using `postback_url`, the `postback_data` parameter is required and must be set to `advanced`. Server responses for callbacks must initiate within 10 seconds to avoid connection timeouts.

---

### Important Parameters

#### Main Parameters
| Parameter | Type | Required / Optional | Description |
| :--- | :--- | :--- | :--- |
| `advertiser_ids` | array | Required (if `target` not set) | An array of up to 25 unique Google advertiser identifiers. |
| `target` | string | Required (if `advertiser_ids` not set) | The domain name associated with the target advertiser account. |
| `location_code` | integer | Optional | Search engine location code (e.g., `2840`). Overrides `location_name` and `location_coordinate`. |
| `depth` | integer | Optional | Number of results to crawl. Defaults to `40`; max value is `700`. |
| `priority` | integer | Optional | Task execution speed. `1` – Normal (default), `2` – High (incurs extra charges). |
| `postback_url` | string | Optional | URL where gzipped results are sent via POST upon task completion. |
| `postback_data` | string | Optional | Must be set to `advanced` if a `postback_url` is provided. |

#### Additional Parameters
| Parameter | Type | Required / Optional | Description |
| :--- | :--- | :--- | :--- |
| `location_name` | string | Optional | Full name of search engine location (e.g., `London,England,United Kingdom`). |
| `platform` | string | Optional | Filter by advertising platform: `all`, `google_play`, `google_maps`, `google_search`, `google_shopping`, `youtube` (Default: `all`). |
| `format` | string | Optional | Filter by ad format: `all`, `text`, `image`, `video`. |
| `date_from` | string | Optional | Start date of time range (`yyyy-mm-dd`). Required if `date_to` is specified. Minimum value: `2018-05-31`. |
| `date_to` | string | Optional | End date of time range (`yyyy-mm-dd`). Required if `date_from` is specified. |

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [task get · advanced](task_get/advanced.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
