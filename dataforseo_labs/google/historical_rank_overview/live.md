---
type: Concept
title: Dataforseo labs - Google - Historical rank overview - Live
description: Documentation for Dataforseo labs - Google - Historical rank overview - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/historical_rank_overview/live
tags: [dataforseo_labs, google, historical_rank_overview, live]
timestamp: 2026-07-05T18:35:10.933Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Historical Rank Overview API

This endpoint provides historical data on the search engine ranking distributions and estimated monthly traffic volumes for both organic and paid keyword results of a specified target domain. It aggregates search engine ranking trends, traffic estimates, and optional demographic clickstream insights on a weekly updated schedule.

---

### Endpoints and Rates
* **Method & Endpoint:** `POST https://api.dataforseo.com/v3/dataforseo_labs/google/historical_rank_overview/live`
* **Format:** JSON (UTF-8)
* **Rate Limits:** Up to 2,000 API calls per minute; maximum 30 simultaneous requests.

---

### Key Request Parameters

| Parameter | Type | Required | Description / Constraints |
| :--- | :--- | :--- | :--- |
| `target` | string | **Yes** | The domain name of the target website (exclude `https://` and `www.`). |
| `location_name` | string | **Yes**\* | Full name of the target location (e.g., `"United Kingdom"`). \*Required if `location_code` is not provided. |
| `location_code` | integer | **Yes**\* | Numeric unique location identifier (e.g., `2840`). \*Required if `location_name` is not provided. |
| `language_name` | string | **Yes**\* | Full name of the target language (e.g., `"English"`). \*Required if `language_code` is not provided. |
| `language_code` | string | **Yes**\* | Short code of the target language (e.g., `"en"`). \*Required if `language_name` is not provided. |
| `date_from` | string | No | Starting date of the time range (`"yyyy-mm-dd"`). Minimal value is `"2020-10-01"`. Defaults to the previous 6 months. |
| `date_to` | string | No | Ending date of the time range (`"yyyy-mm-dd"`). Defaults to today's date. |
| `correlate` | boolean | No | Matches data with previously obtained datasets to prevent inconsistencies. Defaults to `true`. |
| `ignore_synonyms`| boolean | No | Excludes highly similar keyword variations from data computations. Defaults to `false`. |
| `include_clickstream_data` | boolean | No | Includes clickstream demographic structures (age, gender) and clickstream-based traffic volume (`clickstream_etv`). Defaults to `false`. **Note: Enabling this parameter doubles the usage cost of the request.** |
| `tag` | string | No | User-defined custom keyword identifier (max 255 characters). |

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
