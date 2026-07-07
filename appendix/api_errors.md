---
type: Concept
title: Appendix - Api errors
description: Documentation for Appendix - Api errors
resource: https://docs.dataforseo.com/v3/appendix/api_errors
tags: [appendix, api_errors]
timestamp: 2026-07-05T19:37:26.118Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves details about tasks within a specific DataForSEO API path that encountered an error during the past 7 days. It is primarily used to collect failed task IDs for webhook resending, and calls to this endpoint are completely free of charge.

---

### Request Details
* **Method:** `POST`
* **Endpoint URL:** `https://api.dataforseo.com/v3/$path/errors`
* **Payload Format:** JSON array (UTF-8)

---

### Key Path Parameter
* **`path`** *(string, required)*: Specifies the target API to scan for errors.
  * **Allowed values:** `serp`, `ai_optimization`, `keywords_data`, `domain_analytics`, `dataforseo_labs`, `backlinks`, `on_page`, `content_analysis`, `merchant`, `app_data`, `business_data`

---

### Key Request Body Parameters

| Parameter | Type | Required/Optional | Constraints & Details |
| :--- | :--- | :--- | :--- |
| **`limit`** | Integer | Optional | Maximum number of returned error tasks. <br>**Default:** `1000` \| **Min:** `1` \| **Max:** `1000` |
| **`offset`** | Integer | Optional | Number of tasks to skip in the results array. <br>**Default & Min:** `0` \| **Max:** `100,000,000` |
| **`filtered_function`** | String | Optional | Filter errors by a specific endpoint URL or webhooks (`pingback_url`, `postback_url`). <br>**Example:** `serp/task_get/advanced` |
| **`datetime_from`** | String | Optional | UTC start time for filtering results within the last 7 days. <br>**Format:** `"yyyy-mm-dd hh-mm-ss +00:00"` |
| **`datetime_to`** | String | Optional | UTC end time for filtering results. Must be greater than `datetime_from`. <br>**Format:** `"yyyy-mm-dd hh-mm-ss +00:00"` |
