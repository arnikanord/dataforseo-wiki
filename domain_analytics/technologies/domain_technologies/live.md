---
type: Concept
title: Domain analytics - Technologies - Domain technologies - Live
description: Documentation for Domain analytics - Technologies - Domain technologies - Live
resource: https://docs.dataforseo.com/v3/domain_analytics/technologies/domain_technologies/live
tags: [domain_analytics, technologies, domain_technologies, live]
timestamp: 2026-07-05T18:31:16.945Z
---
<!-- AUTO:breadcrumbs -->
Up: [technologies overview](../overview.md) · [domain analytics overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Domain Technologies API

This endpoint retrieves a targeted list of software, web development frameworks, and technologies utilized on a specific domain. It also provides essential domain metadata alongside contact details (emails, phone numbers, and social URLs) found on the target website.

---

### API Details
* **Endpoint:** `POST https://api.dataforseo.com/v3/domain_analytics/technologies/domain_technologies/live`
* **Content-Type:** `application/json`

### Constraints & Rate Limits
* **Task Limit:** You can set only **one** task at a time for this live endpoint.
* **Rate Limits:** Maximum of **2,000 requests per minute**.
* **Encoding:** All POST data must be JSON formatted and UTF-8 encoded.

### Request Body Parameters

| Field Name | Type | Key Status | Description |
| :--- | :--- | :--- | :--- |
| `target` | string | **Required** | The domain name of the website to analyze (e.g., `"dataforseo.com"`). Results are strictly limited to this specified domain. |

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
