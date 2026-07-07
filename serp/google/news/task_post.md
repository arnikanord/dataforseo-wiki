---
type: API Endpoint
title: Serp - Google - News - Task post
description: Documentation for Serp - Google - News - Task post
resource: https://docs.dataforseo.com/v3/serp/google/news/task_post
tags: [serp, google, news, task_post]
timestamp: 2026-07-05T17:19:40.537Z
---
<!-- AUTO:breadcrumbs -->
Up: [news overview](overview.md) · [google overview](../overview.md) · [serp overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google News SERP API - Task Post

This API allows you to schedule tasks to retrieve localized Google News search engine results for desktop devices based on specific keywords, locations, and languages. It supports both execution callbacks (pingbacks/postbacks) and manual result retrieval using unique task identifiers.

#### Important Constraints

*   **Rate Limits:** Up to 2,000 API calls per minute, with a maximum of 100 tasks per single POST request body.
*   **Keyword Limit:** Maximum of 700 characters; queries containing `cache:` will return a validation error. Note that advanced operators (e.g., `site:`, `filetype:`) multiply the task cost by 5.
*   **Location/Language Rules:** You must provide either a location code (`location_code`), a location name (`location_name`), or GPS coordinates (`location_coordinate`). Additionally, you must specify either a language name (`language_name`) or language code (`language_code`).

#### Key Parameters

| Parameter | Type | Required / Optional | Description |
| :--- | :--- | :--- | :--- |
| `keyword` | String | **Required** | The search term (up to 700 characters). Special characters must be URL-encoded (e.g., `%2B` for `+`). |
| `location_code` | Integer | **Required*** | Search engine location code (e.g., `2840`). *Required if `location_name` or `location_coordinate` is not provided.* |
| `language_code` | String | **Required*** | Search engine language code (e.g., `en`). *Required if `language_name` is not provided.* |
| `location_name` | String | **Required*** | Full name of the target location. *Required if `location_code` or `location_coordinate` is not provided.* |
| `language_name` | String | **Required*** | Full name of the target language. *Required if `language_code` is not provided.* |
| `location_coordinate`| String | **Required*** | GPS coordinates formatted as `"latitude,longitude,radius"`. *Required if `location_code` or `location_name` is not provided.* |
| `depth` | Integer | Optional | Number of results to parse from the SERP. Default is `10`; maximum is `700`. |
| `priority` | Integer | Optional | Task priority. `1` for normal execution (default), `2` for high priority (additional charges apply). |
| `postback_url` | String | Optional | URL where zipped task results are sent automatically upon completion. |
| `postback_data` | String | **Required*** | The expected data format (`advanced` or `html`). *Required if `postback_url` is defined.* |
| `calculate_rectangles`| Boolean | Optional | Set to `true` to calculate pixel rankings for SERP elements. *Note: Multiplies task cost by 2.* |

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live · advanced](live/advanced.md)
- [live · html](live/html.md)
- [task get · advanced](task_get/advanced.md)
- [task get · html](task_get/html.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
