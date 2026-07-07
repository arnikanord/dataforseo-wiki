---
type: Concept
title: Keywords data - Bing - Audience estimation - Job functions
description: Documentation for Keywords data - Bing - Audience estimation - Job functions
resource: https://docs.dataforseo.com/v3/keywords_data/bing/audience_estimation/job_functions
tags: [keywords_data, bing, audience_estimation, job_functions]
timestamp: 2026-07-05T18:22:00.618Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### API Description
This API retrieves a comprehensive list of job functions supported by the Bing Ads Audience Estimation endpoint. It provides unique job function identifiers and names, which can be utilized for targeting configurations in audience estimation queries.

---

### API Endpoint & Auth
* **HTTP Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/keywords_data/bing/audience_estimation/job_functions`
* **Authentication:** Basic Auth (`login` and `password` credentials base64-encoded in the HTTP Authorization header).

---

### Important Response Parameters

The API returns a JSON response containing metadata and a `result` array with the following key fields:

| Field Name | Type | Description |
| :--- | :--- | :--- |
| **`tasks.result.job_function_id`** | integer | The unique identifier of the supported job function. |
| **`tasks.result.job_function_name`** | string | The human-readable name of the job function. |
| **`status_code`** | integer | General API response status code (e.g., `20000` indicates success). |
| **`cost`** | float | The cost of the API request in USD (which is $0.00/free for this endpoint). |

---

### Constraints & Pricing
* **Pricing:** Using this API is completely free of charge (your account balance will not be debited).
* **Content-Type:** The request must include the header `'Content-Type: application/json'`.
