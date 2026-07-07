---
type: Concept
title: Dataforseo labs - Categories list
description: Documentation for Dataforseo labs - Categories list
resource: https://docs.dataforseo.com/v3/dataforseo_labs/categories_list
tags: [dataforseo_labs, categories_list]
timestamp: 2026-07-05T18:36:26.023Z
---
<!-- AUTO:breadcrumbs -->
Up: [dataforseo labs overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves the complete list of Google product and service categories supported by the DataForSEO Labs API. Calling this API is entirely free of charge, and it returns structured category details including names, unique codes, and parent-child hierarchical relationships.

---

### Endpoint Information
* **HTTP Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/dataforseo_labs/categories`
* **Authentication:** HTTP Basic Auth (using your account credentials)
* **Pricing/Cost:** Free ($0.00 USD)

---

### Key Response Parameters

| Parameter | Type | Description | Constraints / Notes |
| :--- | :--- | :--- | :--- |
| `tasks` | Array | Contains information about the processed task. | Contains a single-task object by default. |
| `result` | Array | Contains the retrieved list of category objects. | Found inside the `tasks` object. |
| `category_code` | Integer | The unique ID of the specific category. | e.g., `10178` |
| `category_name` | String | The full string name of the category. | e.g., `"Apparel Accessories"` |
| `category_code_parent` | Integer | The code of the direct parent (superordinate) category. | Returns `null` if the category is at the top-level (root). |
