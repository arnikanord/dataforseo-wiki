---
type: Concept
title: Domain analytics - Technologies - Technologies summary - Live
description: Documentation for Domain analytics - Technologies - Technologies summary - Live
resource: https://docs.dataforseo.com/v3/domain_analytics/technologies/technologies_summary/live
tags: [domain_analytics, technologies, technologies_summary, live]
timestamp: 2026-07-05T18:29:50.718Z
---
<!-- AUTO:breadcrumbs -->
Up: [technologies overview](../overview.md) · [domain analytics overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint provides aggregated domain counts distributed by countries, languages, and keywords for specified target technologies, categories, groups, or keywords. It is a live service that helps analyze the market share and distribution of websites utilizing specific web technologies.

### **Endpoint**
* **Method:** `POST`
* **URL:** `https://api.dataforseo.com/v3/domain_analytics/technologies/technologies_summary/live`

---

### **Important Parameters & Constraints**

At least **one** of the target filter arrays (`technology_paths`, `groups`, `categories`, `technologies`, or `keywords`) must be provided. 

| Parameter | Type | Required | Constraints & Description |
| :--- | :--- | :--- | :--- |
| `technology_paths` | array | Conditional | Target technology paths (format: `"$group_id.$category_id"` and `name`). **Max: 10 paths**. |
| `groups` | array | Conditional | IDs of target technology groups (e.g., `["sales", "marketing"]`). **Max: 10 groups**. |
| `categories` | array | Conditional | IDs of target technology categories (e.g., `["crm"]`). **Max: 10 categories**. |
| `technologies` | array | Conditional | Target technology names (e.g., `["Nginx", "Salesforce"]`). **Max: 10 technologies**. |
| `keywords` | array | Conditional | Keywords in the website's title, description, or meta keywords. **Max: 10 keywords**. |
| `mode` | string | Optional | Search matches mode: `as_is` (default) for exact matches, or `entry` for partial matches. |
| `filters` | array | Optional | Filter criteria for domains (supports: `domain_rank`, `last_visited`, `country_iso_code`, `language_code`, `content_language_code`). **Max: 8 filters**. |
| `internal_list_limit` | integer | Optional | Limit on items in response arrays (`countries`, `languages`, `keywords`, etc.). **Min: 1, Max: 10000, Default: 10**. |
| `tag` | string | Optional | User-defined task identifier. **Max: 255 characters**. |

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
