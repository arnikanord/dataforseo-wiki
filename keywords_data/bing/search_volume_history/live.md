---
type: Concept
title: Keywords data - Bing - Search volume history - Live
description: Documentation for Keywords data - Bing - Search volume history - Live
resource: https://docs.dataforseo.com/v3/keywords_data/bing/search_volume_history/live
tags: [keywords_data, bing, search_volume_history, live]
timestamp: 2026-07-05T18:17:56.011Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint provides real-time historical search volume data from Bing for up to 1000 keywords in a single POST request without requiring separate task creation and retrieval calls. Users can retrieve granular trend data formatted in daily, weekly, or monthly intervals matching targeted locations, languages, and device types.

---

### Important Parameters

#### Request (POST Body)
* **`keywords`** *(array, Required)*: An array of up to 1000 keywords (maximum 100 characters each) to analyze.
* **`location_name` | `location_code` | `location_coordinate`** *(Required)*: Must specify at least one location identifier. Coordinates must be provided in `"latitude,longitude"` format.
* **`language_name` | `language_code`** *(Required)*: Must specify the search engine language name (e.g., `"English"`) or its code (e.g., `"en"`).
* **`period`** *(string, Optional)*: Aggregation interval for history metrics. Accepted values: `monthly` (up to 24 months), `weekly` (up to 15 weeks), or `daily` (up to 45 days). Default is `monthly`. 
* **`device`** *(array, Optional)*: Filter results by device platform. Allowed values: `desktop`, `mobile`, `tablet`, and `non_smartphones`.
* **`date_from` / `date_to`** *(string, Optional)*: Custom date range boundaries formatted as `"yyyy-mm-dd"`.

---

### Constraints and Limits
* **Maximum Keywords:** 1000 per single request.
* **Rate Limits:** Up to 2000 API calls per minute.
* **Keyword Encoding:** All keywords are automatically converted to lowercase.
* **Date Range Limits:** Minimum starting boundary is 24 months back, and the maximum ending boundary is 1 day ago. Custom ranges are generally not recommended over default presets.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
