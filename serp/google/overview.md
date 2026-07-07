---
type: Concept
title: Serp - Google - Overview
description: Documentation for Serp - Google - Overview
resource: https://docs.dataforseo.com/v3/serp/google/overview
tags: [serp, google, overview]
timestamp: 2026-07-05T17:11:11.310Z
---
<!-- AUTO:breadcrumbs -->
Up: [serp overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google SERP API delivers highly accurate search engine results tailored to specific keywords, locations, languages, devices, and operating systems. It supports real-time data retrieval via the Live method, asynchronous processing via the Standard method, and offers data outputs across Regular, Advanced, and raw HTML formats.

### Most Important Parameters

* **`keyword`** (string, Required): The search query. The use of specialized search operators (e.g., `site:`, `filetype:`) incurs additional costs.
* **`location`** (string/integer, Required): The target geographic location for the search emulation.
* **`language`** (string, Required): The target language code of the search results.
* **`device`** (string, Optional): The emulation device type (`desktop` or `mobile`). Note that Google News and Google Images tools are restricted to `desktop`.
* **`os`** (string, Optional): The target operating system (`Windows`, `macOS` for desktop; `iOS`, `Android` for mobile).
* **`calculate_rectangles`** (boolean, Optional): Enables pixel ranking by calculating the exact position and coordinate bounding boxes of SERP elements (organic only; doubles base cost).
* **`depth`** (integer, Optional): Sets the number of results to retrieve. Setting this parameter above the default value increases the query cost.
* **`postback_url` / `pingback_url`** (string, Optional): Webhook URLs used in the Standard method to deliver data or task completion notifications. 

### Constraints and Limits

* **Rate Limits:** Maximum of 2,000 combined POST and GET API calls per minute.
* **Payload Limits:** Individual POST requests cannot contain more than 100 tasks.
* **Device Restrictions:** Google News and Google Images searches are constrained exclusively to `desktop` and do not support mobile OS options.
* **Historical Factors:** System-level queries completely ignore search history, user preferences, and personalized search parameters.

<!-- AUTO:child-links -->
## Pages in this section

- [languages](languages.md)
- [locations](locations.md)
- [ads advertisers](ads_advertisers/overview.md)
- [ads search](ads_search/overview.md)
- [ai mode](ai_mode/overview.md)
- [autocomplete](autocomplete/overview.md)
- [dataset info](dataset_info/overview.md)
- [dataset search](dataset_search/overview.md)
- [events](events/overview.md)
- [finance explore](finance_explore/overview.md)
- [finance markets](finance_markets/overview.md)
- [finance quote](finance_quote/overview.md)
- [finance ticker search](finance_ticker_search/overview.md)
- [images](images/overview.md)
- [jobs](jobs/overview.md)
- [local finder](local_finder/overview.md)
- [maps](maps/overview.md)
- [news](news/overview.md)
- [organic](organic/overview.md)
- [search by image](search_by_image/overview.md)
<!-- /AUTO:child-links -->
