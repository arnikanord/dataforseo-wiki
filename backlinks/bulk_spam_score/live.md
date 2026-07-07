---
type: Concept
title: Backlinks - Bulk spam score - Live
description: Documentation for Backlinks - Bulk spam score - Live
resource: https://docs.dataforseo.com/v3/backlinks/bulk_spam_score/live
tags: [backlinks, bulk_spam_score, live]
timestamp: 2026-07-05T18:57:06.539Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Bulk Spam Score API

This endpoint retrieves proprietary spam scores on a 0 to 100 scale for specified domains, subdomains, and pages. It allows you to programmatically analyze traffic and link safety metrics for multiple online assets in real time.

#### API Endpoint
* **Method:** `POST`
* **URL:** `https://api.dataforseo.com/v3/backlinks/bulk_spam_score/live`

#### Key Request Parameters & Constraints

| Parameter | Type | Required | Description & Constraints |
| :--- | :--- | :--- | :--- |
| `targets` | Array | **Yes** | An array of domains, subdomains, or webpage URLs to analyze. <br>• Maximum of **1,000 items** per request.<br>• Domains and subdomains must omit `https://` and `www.`<br>• Pages must use absolute URLs (e.g., `https://example.com/page`). |
| `tag` | String | No | A user-defined identifier to match tasks with responses. <br>• Maximum of **255 characters**. |

#### Rate Limits & Headers
* **Content-Type:** `application/json` (UTF-8 encoded JSON body)
* **Authentication:** Basic Access Authentication (using your DataForSEO API credentials)
* **Rate Limits:** Maximum of **2,000 API calls per minute** and up to **30 simultaneous requests**.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
