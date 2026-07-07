---
type: Concept
title: Backlinks - Referring domains - Live
description: Documentation for Backlinks - Referring domains - Live
resource: https://docs.dataforseo.com/v3/backlinks/referring_domains/live
tags: [backlinks, referring_domains, live]
timestamp: 2026-07-05T18:54:06.113Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint provides a detailed overview of referring domains pointing to a specified target domain, subdomain, or webpage. It delivers aggregated backlink metrics, search criteria filters, and domain details on a customizable ranking scale.

### Important Parameters

| Parameter | Type | Required/Optional | Constraints | Description |
| :--- | :--- | :--- | :--- | :--- |
| `target` | string | **Required** | Without `https://` / `www.` for domains; absolute URL for pages. | Domain, subdomain, or webpage to get referring domains for. |
| `limit` | integer | Optional | Default: `100`, Max: `1000` | The maximum number of returned domains in the results. |
| `backlinks_status_type` | string | Optional | `all`, `live` (Default), `lost` | Filters backlinks to return and count based on status. |
| `filters` | array | Optional | Max 8 filters | Array of results filtering parameters (e.g., `["backlinks", ">", 100]`). |
| `backlinks_filters` | array | Optional | N/A | Filters the initial backlinks dataset included for metrics calculations. |
| `order_by` | array | Optional | Max 3 rules | Sorting rules for results (e.g., `["rank,desc"]`). |
| `rank_scale` | string | Optional | `one_hundred`, `one_thousand` (Default) | Defines the rating scale used for ranking metrics. |

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
