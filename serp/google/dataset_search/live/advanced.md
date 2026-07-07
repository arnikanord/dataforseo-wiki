---
type: Concept
title: Serp - Google - Dataset search - Live - Advanced
description: Documentation for Serp - Google - Dataset search - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/dataset_search/live/advanced
tags: [serp, google, dataset_search, live, advanced]
timestamp: 2026-07-05T17:29:46.329Z
---
<!-- AUTO:breadcrumbs -->
Up: [dataset search overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Google Dataset Search Advanced API

The Live Google Dataset Search Advanced API retrieves real-time search engine results from Google Dataset Search based on a specified keyword. It allows users to filter results by file format, usage rights, topic, and publication date to obtain highly targeted dataset metadata.

#### Endpoint
`POST https://api.dataforseo.com/v3/serp/google/dataset_search/live/advanced`

#### Critical Request Parameters

| Parameter | Type | Required/Optional | Constraints & Allowed Values | Description |
| :--- | :--- | :--- | :--- | :--- |
| `keyword` | string | **Required** | Max 700 chars | The search term; auto-decodes `%##` (e.g., use `%25` for `%` and `%2B` for `+`). |
| `language_code` | string | Optional | Only allowed value: `en` | The language code of the search engine. Alternative to `language_name`. |
| `depth` | integer | Optional | Default: `20`, Max: `200` | The number of results to parse. Accounts are billed per batch of up to 20 results. |
| `device` | string | Optional | Only allowed value: `desktop` | Specifies the targeted device type. |
| `last_updated`| string | Optional | `1m`, `1y`, `3y` | Filters results by when they were last updated. |
| `file_formats` | array | Optional | `other`, `archive`, `text`, `image`, `document`, `tabular` | Filters datasets by their file format types. |
| `usage_rights`| string | Optional | `commercial`, `noncommercial` | Filters datasets by license terms. |
| `is_free` | boolean | Optional | `true`, `false` | Filters for free vs. paid datasets. |
| `topics` | array | Optional | `humanities`, `social_sciences`, `life_sciences`, `agriculture`, `natural_sciences`, `geo`, `computer`, `architecture_and_urban_planning`, `engineering` | Filters datasets by specific categories. |

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [task get · advanced](../task_get/advanced.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
