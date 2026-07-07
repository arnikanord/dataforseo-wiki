---
type: Concept
title: Domain analytics - Technologies - Technology stats - Live
description: Documentation for Domain analytics - Technologies - Technology stats - Live
resource: https://docs.dataforseo.com/v3/domain_analytics/technologies/technology_stats/live
tags: [domain_analytics, technologies, technology_stats, live]
timestamp: 2026-07-05T18:30:10.904Z
---
<!-- AUTO:breadcrumbs -->
Up: [technologies overview](../overview.md) · [domain analytics overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Technology Stats API

This endpoint provides historical data on the number of domains across different countries and languages that use a specified technology, starting from October 31, 2022. It allows users to track technology adoption and distribution over a customized time range.

#### Connection Details
*   **Method:** `POST`
*   **Endpoint:** `https://api.dataforseo.com/v3/domain_analytics/technologies/technology_stats/live`
*   **Headers:**
    *   `Authorization: Basic <credentials>`
    *   `Content-Type: application/json`

#### Request Parameters

| Parameter | Type | Required | Constraints | Description |
| :--- | :--- | :--- | :--- | :--- |
| `technology` | string | **Yes** | Must match names from the allowed technology list (e.g., `"Salesforce"`, `"jQuery"`). | The target technology to analyze. |
| `date_from` | string | No | Format: `yyyy-mm-dd`<br>Min: `2022-10-31` | Starting date of the time range. Defaults to `2022-10-31`. |
| `date_to` | string | No | Format: `yyyy-mm-dd` | Ending date of the time range. Defaults to the current date. |
| `tag` | string | No | Max length: 255 characters | User-defined task identifier returned in the response. |

#### Constraints & Limits
*   Data must be submitted in JSON format (UTF-8 encoding).
*   The system supports a maximum rate of 2,000 API requests per minute.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
