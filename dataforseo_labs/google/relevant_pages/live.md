---
type: Concept
title: Dataforseo labs - Google - Relevant pages - Live
description: Documentation for Dataforseo labs - Google - Relevant pages - Live
resource: https://docs.dataforseo.com/v3/dataforseo_labs/google/relevant_pages/live
tags: [dataforseo_labs, google, relevant_pages, live]
timestamp: 2026-07-05T18:34:25.811Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [dataforseo labs overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint returns performance metrics and rankings for web pages relevant to a specified target domain across different Search Engine Result Page (SERP) features. It provides comprehensive data on paid, organic, local pack, and featured snippet visibility, including estimated traffic volumes and Optional clickstream-based demographics.

---

### Important Parameters

#### Request/Response Context (Outer Level)
* **`tasks`** *(array)*: Contains the list of generated tasks.
  * **`id`** *(string)*: A unique task identifier formatted as a UUID.
  * **`status_code`** *(integer)*: Task status code; ranges from `10000` to `60000`.
  * **`result`** *(array)*: Array containing the bulk SEO and ranking payload.

#### Core Page Identification & Target Fields
* **`target`** *(string)*: The target domain specified in the corresponding POST request.
* **`items`** *(array)*: A detailed list of relevant pages and their associated ranking metrics.
  * **`page_address`** *(string)*: The absolute URL of the analyzed relevant page.
  * **`metrics`** *(object)*: Contains nested traffic, SERP positions (`pos_1`, `pos_2_3` to `pos_91_100`), and clickstream objects divided into:
    * **`organic`** *(object)*: Organic search ranking statistics, including `etv` (Estimated Traffic Volume) and `estimated_paid_traffic_cost` (equivalent PPC value).
    * **`paid`** *(object)*: Paid advertisement KPIs and traffic costs.
    * **`featured_snippet`** *(object)*: Performance data specifically captured from Google Featured Snippets.
    * **`local_pack`** *(object)*: Performance data captured from Google Local Pack results.

---

### Constraints & Dependencies
* **Clickstream Activation**: Fields such as `clickstream_etv`, `clickstream_gender_distribution` (`female`/`male`), and `clickstream_age_distribution` (ranges from `18-24` to `55-64`) will return empty or null unless the payload request parameter `include_clickstream_data` is explicitly set to `true`.
* **Null Handling**: Location and language attributes (`location_code`, `language_code`) fallback to `null` if no corresponding data is specified or available in the system database.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
