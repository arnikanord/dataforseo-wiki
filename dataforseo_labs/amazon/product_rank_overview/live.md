---
type: Concept
title: Dataforseo labs - Amazon - Product rank overview - Live
description: Documentation for Dataforseo labs - Amazon - Product rank overview - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/amazon/product_rank_overview/live
tags: [dataforseo_labs, amazon, product_rank_overview, live]
timestamp: 2026-07-05T18:44:56.109Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves comprehensive organic and paid Amazon SERP ranking metrics for specifically targeted ASINs. It allows users to analyze visibility trends, keyword positions, and search volume performance across supported geolocations.

---

### Important Parameters

| Parameter | Type | Required / Optional | Constraints & Notes |
| :--- | :--- | :--- | :--- |
| `asins` | array (string) | **Required** | Minimum 1, maximum 1,000 product ASINs. Letter codes must be entirely in **uppercase** (e.g., `B01LW2SL7R`). |
| `location_name` | string | **Required** (if no `location_code`) | Name of target location. Only supports US, Egypt, Saudi Arabia, and UAE (e.g., `United States`). |
| `location_code` | integer | **Required** (if no `location_name`) | Unique location identifier code (e.g., `2840`). |
| `language_name` | string | **Required** (if no `language_code`) | Name of the language (e.g., `English`). |
| `language_code` | string | **Required** (if no `language_name`) | Language code (e.g., `en`). |
| `tag` | string | Optional | User-defined identifier for task tracking. Character limit is 255. |

---

### Constraints

* **Rate Limits:** Maximum of 2,000 API calls per minute and a limit of 30 simultaneous requests.
* **Geographic Scope:** Restrictive location coverage (US, Egypt, Saudi Arabia, and UAE only). 
* **Data Refresh:** Database metrics are updated on a weekly schedule.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
