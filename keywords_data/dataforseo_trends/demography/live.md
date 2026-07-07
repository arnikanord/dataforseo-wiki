---
type: Concept
title: Keywords data - Dataforseo trends - Demography - Live
description: Documentation for Keywords data - Dataforseo trends - Demography - Live
resource: https://docs.dataforseo.com/v3/keywords_data/dataforseo_trends/demography/live
tags: [keywords_data, dataforseo_trends, demography, live]
timestamp: 2026-07-05T18:26:30.617Z
---
<!-- AUTO:breadcrumbs -->
Up: [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves the demographic breakdown (by age and gender groups) of keyword popularity for up to 5 specified terms based on DataForSEO Trends data. It aggregates user behavior and content association data to provide targeted insights across Google Search, News, and Shopping networks.

### Important Parameters

* **`keywords`** (Array of Strings, Required): A list of up to 5 keywords to analyze; special characters, UTF symbols, and emojis should be avoided.
* **`location_name`** or **`location_code`** (String/Integer, Optional): The search engine location name (e.g., `"United Kingdom"`) or numeric location code (e.g., `2840`) to retrieve country-specific results; defaults to global results if both are omitted.
* **`type`** (String, Optional): The trend source platform. Supported values: `web` (default), `news`, or `ecommerce`.
* **`date_from`** & **`date_to`** (String, Optional): The date range for the query formatted as `"yyyy-mm-dd"`. `date_from` has a minimum value restriction of `2004-01-01` for `web` and `2008-01-01` for other types.
* **`time_range`** (String, Optional): Preset time intervals (e.g., `past_30_days`, `past_5_years`) used only if specific start and end dates are not defined.

### Constraints

* **Payload Limitations:** You can specify a maximum of 5 keywords per request array.
* **Rate Limits:** The system allows up to 2,000 API calls per minute, with a limit of 30 requests sent simultaneously.
* **Billing Policy:** DataForSEO charges accounts per individual API request, regardless of the number of keywords included in the payload array.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
