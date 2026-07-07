---
type: Concept
title: Dataforseo labs - Amazon - Related keywords - Live
description: Documentation for Dataforseo labs - Amazon - Related keywords - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/amazon/related_keywords/live
tags: [dataforseo_labs, amazon, related_keywords, live]
timestamp: 2026-07-05T18:44:10.620Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves keyword suggestions appearing in the "Related Searches" section on Amazon for a specified seed keyword, complete with search volume information. It utilizes a depth-first search algorithm to pull related query hierarchies up to a user-defined search depth.

### Endpoint
`POST https://api.dataforseo.com/v3/dataforseo_labs/amazon/related_keywords/live`

### Important Parameters

| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `keyword` | string | **Yes** | The seed keyword specified in lowercase format (UTF-8). |
| `location_name` | string | **Yes\*** | Full name of the location (e.g., `United States`). \*Required if `location_code` is missing. |
| `location_code` | integer | **Yes\*** | Numerical code of the location (e.g., `2840`). \*Required if `location_name` is missing. |
| `language_name` | string | **Yes\*** | Full name of the language (e.g., `English`). \*Required if `language_code` is missing. |
| `language_code` | string | **Yes\*** | Language code (e.g., `en`). \*Required if `language_name` is missing. |
| `depth` | integer | No | Depth of relation search (`0` to `4`). Default is `1` (up to 6 keywords); maximum is `4` (up to 1554 keywords). |
| `limit` | integer | No | Maximum number of returned keywords. Default: `100`; Maximum: `1000`. |
| `include_seed_keyword` | boolean | No | Includes search and volume data for the seed keyword in the response. Default: `false`. |
| `ignore_synonyms` | boolean | No | Filters out highly similar keywords to return only unique, core keywords. Default: `false`. |

### Constraints & Limitations
* **Supported Locations:** Currently limited to the United States (US), Egypt, Saudi Arabia, and the United Arab Emirates.
* **Rate Limits:** Supports up to 2,000 API calls per minute, with a maximum of 30 requests sent simultaneously.
* **Payload Format:** Accepts parameters within a standard JSON body structure in UTF-8 encoding.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
