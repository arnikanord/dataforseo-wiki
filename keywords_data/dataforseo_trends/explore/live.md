---
type: Concept
title: Keywords data - Dataforseo trends - Explore - Live
description: Documentation for Keywords data - Dataforseo trends - Explore - Live
resource: https://docs.dataforseo.com/v3/keywords_data/dataforseo_trends/explore/live
tags: [keywords_data, dataforseo_trends, explore, live]
timestamp: 2026-07-05T18:25:55.612Z
---
<!-- AUTO:breadcrumbs -->
Up: [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### DataForSEO Trends Explore Live API

This API endpoint provides real-time search engine popularity trends for up to five keywords across Google Search, News, and Shopping. It combines web page metadata, news listings, and anonymous user behavior to supply detailed comparative search interest index graphs over custom timeframes.

* **Endpoint:** `POST https://api.dataforseo.com/v3/keywords_data/dataforseo_trends/explore/live`
* **Content-Type:** `application/json` (UTF-8)

#### Key Request Parameters

| Parameter | Type | Required | Constraints / Description |
| :--- | :--- | :---: | :--- |
| `keywords` | array | **Yes** | Maximum of 5 keywords per request array. |
| `location_name` | string | No | Full name of the target country (e.g., `"United Kingdom"`). Mutually exclusive with `location_code`. |
| `location_code` | integer | No | Search engine location code (e.g., `2840`). Mutually exclusive with `location_name`. |
| `type` | string | No | Source platform. Accepted values: `web` (default), `news`, `ecommerce`. |
| `date_from` | string | No | Format: `"yyyy-mm-dd"`. Min value: `2004-01-01` for `web`, `2008-01-01` for others. |
| `date_to` | string | No | Format: `"yyyy-mm-dd"`. Defaults to today's date. |
| `time_range` | string | No | Predefined ranges (e.g., `past_7_days`, `past_12_months`, `past_5_years`). Ignored if dates are set. |

#### Limits & Constraints
* **Rate Limits:** Maximum of 2,000 API calls per minute; up to 30 simultaneous requests.
* **Pricing:** Accounts are charged per request, regardless of whether 1 or 5 keywords are included in the array.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
