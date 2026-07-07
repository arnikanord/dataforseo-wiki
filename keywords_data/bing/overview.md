---
type: Concept
title: Keywords data - Bing - Overview
description: Documentation for Keywords data - Bing - Overview
resource: https://docs.dataforseo.com/v3/keywords_data/bing/overview
tags: [keywords_data, bing, overview]
timestamp: 2026-07-05T18:14:46.231Z
---
<!-- AUTO:breadcrumbs -->
Up: [keywords data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Bing Keywords Data API provides comprehensive search data, including search volume, keyword performance, and audience estimation, sourced directly from the Bing Ads API. It supports targeted analysis based on specific location and language parameters using either instant 'Live' processing or cost-effective 'Standard' asynchronous processing.

### Key Parameters
* **`location`**: Specific target location parameter (must match locations supported in the Bing Ads API).
* **`language`**: Specific target language parameter to filter results.
* **`pingback_url` / `postback_url`**: Optional endpoints specified in Standard execution to receive notifications or payload results once tasks are completed.

### Constraints & Limitations
* **Content Restrictions**: Strict adherence to Microsoft Advertising Policies; keywords related to weapons, tobacco, drugs, violence, or terrorism are banned. 
* **Batch Failure Rule**: If a single keyword in a batch (e.g., of 100 keywords) violates policy guidelines, no data will be returned for the entire batch.
* **Rate Limits**: A maximum rate limit of 2,000 API calls per minute.
* **Data Refresh Delay**: Data for the previous calendar month can take up to 72 hours to populate (e.g., requests made between the 1st and 3rd of a month may return data from two months prior).

<!-- AUTO:child-links -->
## Pages in this section

- [languages](languages.md)
- [locations](locations.md)
- [audience estimation](audience_estimation/index.md)
- [keyword performance](keyword_performance/index.md)
- [keyword suggestions for url](keyword_suggestions_for_url/index.md)
- [keywords for keywords](keywords_for_keywords/index.md)
- [keywords for site](keywords_for_site/index.md)
- [search volume](search_volume/index.md)
- [search volume history](search_volume_history/index.md)
<!-- /AUTO:child-links -->
