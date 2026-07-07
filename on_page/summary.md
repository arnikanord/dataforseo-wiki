---
type: Concept
title: On page - Summary
description: Documentation for On page - Summary
resource: https://docs.dataforseo.com/v3/on_page/summary
tags: [on_page, summary]
timestamp: 2026-07-05T18:46:30.513Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint returns a comprehensive diagnostic summary of a website's on-page search engine optimization (SEO) performance and crawling metrics. It provides detailed diagnostic indicators including crawl status, SSL validation, domain configuration checks, and extensive page-level content, speed, and link integrity metrics.

---

### Important Parameters & Constraints

#### **Global Response Parameters**
* **`status_code`** *(integer)*: Indicates the general operational status of the response. Refer to the [Errors Appendix](https://docs.dataforseo.com/v3/appendix/errors) to build necessary error-handling conditions.
* **`tasks`** *(array)*: Contains an array of diagnostic tasks. Each task contains:
  * **`id`** *(string)*: A unique task identifier returned strictly in the **UUID** format.
  * **`status_code`** *(integer)*: Individual task status code ranging from **10000 to 60000**.

#### **Crawl Session Parameters (`result`)**
* **`crawl_progress`** *(string)*: Indicates the real-time status of the crawl. Must be either `in_progress` or `finished`.
* **`crawl_stop_reason`** *(string)*: Specific reason why crawling terminated. Allowed values are:
  * `limit_exceeded` *(reached specified `max_crawl_pages`)*
  * `empty_queue` *(fully crawled all URLs)*
  * `force_stopped` *(halted via API)*
  * `unexpected_exception` *(internal crawler system error)*

#### **Domain Configuration Parameters (`domain_info`)**
* **`extended_crawl_status`** *(string)*: Root crawl diagnostic blocker. Returns values such as `no_errors`, `site_unreachable`, `invalid_page_status_code` (first page returns status code $\ge400$), `forbidden_meta_tag`, `forbidden_robots`, `forbidden_http_header`, or `too_many_redirects` ($\ge10$ redirects).
* **`ssl_info.valid_certificate`** *(boolean)*: True if the SSL certificate is fully active and not expired, suspended, or revoked.

#### **Core Page Metrics (`page_metrics`)**
* **`onpage_score`** *(float)*: A calculated SEO health indicator scored on a **0 to 100** point scale.
* **`checks`** *(object)*: Contains diagnostic page counts under critical SEO warning constraints:
  * **`title_too_long`**: Number of pages exceeding **65 characters** (requires `canonical` check to be `true`).
  * **`title_too_short`**: Number of pages under **30 characters** (requires `canonical` check to be `true`).
  * **`large_page_size`**: Number of pages exceeding **1 megabyte** (requires `canonical` check to be `true`).
  * **`size_greater_than_3mb`**: Number of pages exceeding **3 megabytes** (requires `canonical` check to be `true`).
  * **`small_page_size`**: Number of pages under **1024 bytes** (requires `canonical` check to be `true`).
  * **`low_content_rate`**: Number of pages where the plaintext-to-page-size ratio is under **0.1** or over **0.9** (requires `canonical` check to be `true`).
  * **`high_waiting_time`**: Pages with Time to First Byte (TTFB) exceeding **1.5 seconds**.
  * **`high_loading_time`**: Pages with a load time exceeding **3.0 seconds**.
