---
type: Concept
title: Appendix - Status
description: Documentation for Appendix - Status
resource: https://docs.dataforseo.com/v3/appendix/status
tags: [appendix, status]
timestamp: 2026-07-05T19:38:00.819Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

# DataForSEO API Status

This API provides real-time information regarding the current operational status of all DataForSEO APIs and system endpoints. If an issue occurs, the response will include a detailed description of the error and the affected services.

## Authentication
Authentication is completed using **Basic Auth** headers, substituting your DataForSEO account credentials:
```http
Authorization: Basic <base64_encoded_credentials>
```

## API Endpoint
* **HTTP Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/appendix/status`

## Constraints & Pricing
* **Rate Limit:** Maximum of **10 requests per minute**.
* **Price:** This API endpoint is entirely **free of charge** (your account will not be billed).

## Key Response Fields

The API server returns a JSON-encoded body containing a `tasks` array. Important payload properties include:

| Field | Type | Description |
| :--- | :--- | :--- |
| `status_code` | integer | General status of the response payload (success code is typically `20000`). |
| `tasks[].id` | string (UUID) | Unique task identifier registered in the system. |
| `tasks[].result[].api` | string | Target API service name (e.g., `serp`, `keywords_data`, `backlinks`). |
| `tasks[].result[].status` | string | Status of the specific API. *Possible values:* `major_outage`, `partial_outage`, `long_response_time`, `long_execution_time`, `webhook_delay`, `send_delay`. |
| `tasks[].result[].endpoints` | array | Contains status profiles for internal communication interfaces (`task_get`, `task_post`, `live`, etc.). |
