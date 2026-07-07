---
type: Concept
title: Backlinks - Anchors - Live
description: Documentation for Backlinks - Anchors - Live
resource: https://docs.dataforseo.com/v3/backlinks/anchors/live
tags: [backlinks, anchors, live]
timestamp: 2026-07-05T18:53:56.811Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves live backlink anchor text data for a specified domain or website. It allows users to filter, sort, and limit anchor link results in real-time to facilitate backlink profile analysis.

### Endpoint
`POST https://api.dataforseo.com/v3/backlinks/anchors/live`

### Important Parameters

| Parameter | Type | Required | Description |
| :--- | :--- | :---: | :--- |
| `target` | string | **Yes** | The domain, subdomain, or webpage to analyze (e.g., `"forbes.com"`). |
| `limit` | integer | No | The maximum number of results to return in the response. |
| `filters` | array | No | Criteria used to filter the anchor text results (e.g., `["anchor", "like", "%news%"]`). |
| `order_by` | array | No | Rules for sorting the returned results (e.g., `["backlinks,desc"]`). |

### Constraints
*   **Authentication:** Requires Basic Authentication using your DataForSEO API credentials (`login` and `password`).
*   **Content-Type:** Must be set to `application/json`.
*   **Payload Format:** The request body must accept an array of objects containing the target parameters.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
