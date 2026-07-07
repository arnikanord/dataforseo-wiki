---
type: Concept
title: Serp - Google - Finance markets - Live - Advanced
description: Documentation for Serp - Google - Finance markets - Live - Advanced
resource: https://docs.dataforseo.com/v3/serp/google/finance_markets/live/advanced
tags: [serp, google, finance_markets, live, advanced]
timestamp: 2026-07-05T17:36:45.922Z
---
<!-- AUTO:breadcrumbs -->
Up: [finance markets overview](../overview.md) · [google overview](../../overview.md) · [serp overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API documentation details the structured response returned when scraping Google Finance Markets search engine results pages (SERPs). It delivers real-time market data—including market indexes, currency asset pairs, and financial instruments—categorized by diverse SERP panels like market trends, news, and user-interest widgets.

---

### Important Request & Metadata Parameters

| Parameter | Type | Constraint / Value | Description |
| :--- | :--- | :--- | :--- |
| `type` | string | Constant: `finance_markets` | Specifies the type of search engine results to retrieve. |
| `se_domain` | string | Optional | The specific search engine domain used for the request. |
| `location_code` | string | Optional | Identifies the localized geography for the market search. |
| `language_code` | string | Optional | Dictates the language of the returned results. |

---

### Key Response Elements & Schema Constraints

#### 1. Core SERP Structures
* **`item_types`** (*array of strings*): Contains the parsed SERP widget types. Allowed values are:
  * `google_finance_hero_groups`
  * `google_finance_explore_market_trends`
  * `google_finance_news`
  * `google_finance_interested`
  * `google_finance_people_also_search`
* **`items`** (*array of objects*): The structural blocks containing the financial data scraped from the page.

#### 2. Financial Item Types & Constraints

##### Market Asset Index Element (`google_finance_market_index_element`)
* **`trend`** (*string*): Must be one of `up`, `down`, or `stable`.
* **`index_value`** (*float*): The numerical value of the index recorded at the timestamp.
* **`timestamp`** (*string*): Formatted strictly in UTC: `yyyy-mm-dd hh-mm-ss +00:00`.

##### Asset Pair Element (`google_finance_asset_pair_element`)
* **`base_symbol`** / **`quote_symbol`** (*string*): Identifiers for the underlying currency pair (e.g., `EUR`, `USD`).
* **`price`** (*float*): The value ratio of the base asset compared to the quote asset.

##### Market Instrument Element (`google_finance_market_instrument_element`)
* **`ticker`** (*string*): Official trading symbol (e.g., `YMW00`).
* **`price_currency`** (*string*): The currency denomination of the instrument (e.g., `USD`).

<!-- AUTO:sibling-links -->
## Related methods

- [overview](../overview.md)
- [live · html](html.md)
- [task get · advanced](../task_get/advanced.md)
- [task get · html](../task_get/html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
