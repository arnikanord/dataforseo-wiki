---
type: Concept
title: Dataforseo labs - Google - Available history - Live
description: Documentation for Dataforseo labs - Google - Available history - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/available_history/live
tags: [dataforseo_labs, google, available_history, live]
timestamp: 2026-07-05T18:36:36.018Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

This endpoint retrieves a list of historically available dates that can be used to set parameters in the Domain Metrics by Categories API. Calling this HTTP GET endpoint is free of charge and helps ensure date inputs correspond to valid historical datasets.

### API Endpoint

*   **HTTP Method:** `GET`
*   **Request URL:** `https://api.dataforseo.com/v3/dataforseo_labs/google/available_history`

### Key Parameters & Response Fields

#### Request
This endpoint does not require any URL parameters or request body parameters.

#### Response Constraints & Key Fields

| Field Name | Type | Constraints / Description |
| :--- | :--- | :--- |
| `status_code` | integer | General status of the response; `20000` indicates a successful execution. |
| `tasks` | array | Main container containing the details of the request payload and status. |
| `tasks[].id` | string | A unique task identifier returned in UUID format. |
| `tasks[].result` | array | List of result objects containing available historical dates. |
| `tasks[].result[].date` | string | **Returned Date:** Available historical date returned in `YYYY-MM-DD` format (e.g., `2022-05-16`). |

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
