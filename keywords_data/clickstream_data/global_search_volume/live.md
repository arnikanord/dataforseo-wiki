---
type: Concept
title: Keywords data - Clickstream data - Global search volume - Live
description: Documentation for Keywords data - Clickstream data - Global search volume - Live
resource: https://docs.dataforseo.com/v3/keywords_data/clickstream_data/global_search_volume/live
tags: [keywords_data, clickstream_data, global_search_volume, live]
timestamp: 2026-07-05T18:27:36.129Z
---
<!-- AUTO:breadcrumbs -->
Up: [clickstream data overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Clickstream Global Search Volume API

This API provides clickstream-based search volume data for up to 1,000 keywords in a single Live request. It delivers average monthly search volume metrics alongside geographic distribution percentage values across all available country locations.

---

### Request Details
- **Method:** `POST`
- **Endpoint:** `https://api.dataforseo.com/v3/keywords_data/clickstream_data/global_search_volume/live`
- **Request Format:** JSON (UTF-8, nested in a container payload array)

---

### Key Parameters & Constraints

#### Request Parameters
- **`keywords`** *(array of strings, Required)*: 
  - Up to **1,000 keywords** per request.
  - Minimum length of **3 characters** per keyword (converted automatically to lowercase).
  - Certain special characters and emojis are restricted.
- **`tag`** *(string, Optional)*: 
  - User-defined identifier used to match tasks with results.
  - Maximum limit of **255 characters**.

#### API Rate Limits & Constraints
- **Concurrent Requests:** Maximum of **30 simultaneous requests**.
- **Rate Limit:** Up to **2,000 API calls per minute**.

---

### Key Response Fields
- **`tasks[].result[].items[].search_volume`** *(integer)*: Estimated monthly global search volume derived from clickstream data.
- **`tasks[].result[].items[].country_distribution`** *(array)*: Shows granular country-level metrics:
  - `country_iso_code` *(string)*: ISO country code.
  - `search_volume` *(integer)*: Country-specific search volume.
  - `percentage` *(float)*: Percentage share of the overall global search volume.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
