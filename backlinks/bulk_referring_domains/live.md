---
type: Concept
title: Backlinks - Bulk referring domains - Live
description: Documentation for Backlinks - Bulk referring domains - Live
resource: https://docs.dataforseo.com/v3/backlinks/bulk_referring_domains/live
tags: [backlinks, bulk_referring_domains, live]
timestamp: 2026-07-05T18:57:20.510Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

The **Bulk Referring Domains Live** endpoint provides real-time information on the number of live referring domains pointing to specified targets, including subdomains and individual webpages. This API allows users to track backlink metrics in bulk across multiple URLs or domains in a single POST request.

### Core Parameters

*   **`targets`** (*array of strings*, Required): An array of up to 1,000 domains, subdomains, or webpage URLs for which to retrieve referring domain metrics. Domains and subdomains must be format-validated without `https://` or `www.` prefix, while individual webpages require absolute URLs containing the protocol.
*   **`tag`** (*string*, Optional): A custom, user-defined identifier of up to 255 characters used to match the request task with its corresponding response payload.

### Constraints

*   **Limit:** Maximum of 1,000 targets can be submitted per single task.
*   **Rate Limits:** Up to 2,000 incoming API calls per minute, with a maximum of 30 concurrent requests processed simultaneously.
*   **Payload Format:** Must be sent in standard JSON format using UTF-8 encoding.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
