---
type: Concept
title: Dataforseo labs - Google - Subdomains - Live
description: Documentation for Dataforseo labs - Google - Subdomains - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/subdomains/live
tags: [dataforseo_labs, google, subdomains, live]
timestamp: 2026-07-05T18:34:16.109Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves real-time performance and ranking data for subdomains associated with a specific target domain across various Google SERP types (including organic, paid, featured snippets, and local packs). It provides deep analytics such as search engine ranking distributions, Estimated Traffic Volume (ETV), and optional demographic clickstream audience data.

### Important Parameters

#### Request Parameters (Nested in `tasks.data`)
* **`target`** (string, Required): The target domain specified in the request to retrieve subdomains for.
* **`location_code`** (integer, Optional): The location identifier used to filter geographic search results.
* **`language_code`** (string, Optional): The language identifier used to filter search results by language.
* **`include_clickstream_data`** (boolean, Optional): If set to `true`, retrieves additional clickstream metrics including clickstream ETV and demographic distributions by age and gender.

#### Response Parameters
* **`status_code`** (integer): Reflects the task run status, falling within the range of `10000-60000`.
* **`tasks`** (array): Main wrapper array containing execution details, cost, and the API payload results.
* **`result.items`** (array): Contains lists of analyzed subdomains along with their dedicated organic and paid metrics.
* **`metrics`** (object): Wrapper containing segmented search metrics objects:
  * **`organic` / `paid` / `featured_snippet` / `local_pack`** (objects): Individual search types containing performance KPIs:
    * **`pos_1` to `pos_91_100`** (integer): SERP position tier distribution counts.
    * **`etv`** (float): Estimated organic/paid monthly traffic volume.
    * **`estimated_paid_traffic_cost`** (float): Estimated monthly traffic cost in USD.
    * **`clickstream_etv`** (integer): Clickstream-based estimated monthly traffic (requires `include_clickstream_data=true`).
    * **`clickstream_gender_distribution` / `clickstream_age_distribution`** (objects): Audience demographic breakdowns (requires `include_clickstream_data=true`).

### Constraints
* **Clickstream Dependency**: Demographic and clickstream parameters (e.g., `clickstream_etv`, age ranges like `18-24`, and gender splits) will look up as `null` or empty unless `include_clickstream_data` is explicitly enabled in the request.
* **Error Handling**: Integrate custom exception handling targeting the explicit API status codes in the task array (`10000` to `60000`).

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
