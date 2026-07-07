---
type: Concept
title: Backlinks - Domain intersection - Live
description: Documentation for Backlinks - Domain intersection - Live
resource: https://docs.dataforseo.com/v3/backlinks/domain_intersection/live
tags: [backlinks, domain_intersection, live]
timestamp: 2026-07-05T18:55:00.612Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Domain Intersection API

The Domain Intersection endpoint returns a list of domains pointing to specified target websites, which is instrumental in identifying competitive backlink gaps. It identifies referring domains that link to your competitors' sites but do not link to yours.

---

#### Endpoint
`POST https://api.dataforseo.com/v3/backlinks/domain_intersection/live`

---

#### Most Important Parameters

| Parameter | Type | Required/Optional | Description |
| :--- | :--- | :--- | :--- |
| **`targets`** | object | **Required** | Object containing up to 20 domains, subdomains, or page URLs to get pointing links for. Domains/subdomains should be stripped of `https://` and `www.` |
| **`exclude_targets`** | array | Optional | Up to 10 domains, subdomains, or URLs to exclude. Results will list referring domains that link to `targets` but not to any listed in this array. |
| **`intersection_mode`** | string | Optional | Determines how results are aggregated. Sets to either `all` (based on all backlinks; default) or `partial` (based only on intersecting backlinks). |
| **`filters`** | array | Optional | Custom filtering rules (maximum of 8 filters) to refine the returned list. |
| **`limit`** | integer | Optional | Output limit. Defaults to `100`; maximum allowed is `1000`. |
| **`order_by`** | array | Optional | Field and direction to sort results (e.g., `["backlinks,desc"]`). Maximum of 3 sorting rules. |

---

#### Constraints & Rate Limits
* **Format:** Send all payload structures as UTF-8 JSON.
* **Rate Limits:** Maximum of 2,000 API calls per minute; no more than 30 concurrent requests globally.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
