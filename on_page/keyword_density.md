---
type: Concept
title: On page - Keyword density
description: Documentation for On page - Keyword density
resource: https://docs.dataforseo.com/v3/on_page/keyword_density
tags: [on_page, keyword_density]
timestamp: 2026-07-05T18:49:20.526Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves keyword density and frequency data for terms appearing on a specified website or web page. It requires a prior [Task Post](https://docs.dataforseo.com/v3/on_page/task_post/) setup with `calculate_keyword_density` activated.

### Connection Metadata
- **HTTP Method:** `POST`
- **Endpoint:** `https://api.dataforseo.com/v3/on_page/keyword_density`
- **Request Format:** JSON (UTF-8)

### Key Parameters and Constraints

| Parameter | Type | Required | Constraints / Description |
| :--- | :--- | :---: | :--- |
| `id` | string | **Yes** | Task ID obtained from the On Page [Task POST](https://docs.dataforseo.com/v3/on_page/task_post/) response. |
| `keyword_length` | integer | **Yes** | Number of words per keyword. Allowed values: `1`, `2`, `3`, `4`, `5`. |
| `url` | string | No | Absolute webpage URL (with `http://` or `https://`). If omitted, data is pulled for the entire website. |
| `limit` | integer | No | Maximum number of keywords returned. Default: `100`. Maximum: `1000`. |
| `filters` | array | No | Rules to filter results. Maximum of 8 logical filters (`and`, `or`) and operators (`regex`, `=`, `like`, etc.). |
| `order_by` | array | No | Rules for sorting returned data (e.g., `["frequency,desc"]`). Maximum of 3 sorting rules. |
| `tag` | string | No | User-defined identifier for task tracking. Maximum 255 characters. |
