---
type: Concept
title: On page - Duplicate tags
description: Documentation for On page - Duplicate tags
resource: https://docs.dataforseo.com/v3/on_page/duplicate_tags
tags: [on_page, duplicate_tags]
timestamp: 2026-07-05T18:47:40.511Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint returns a detailed breakdown of pages with duplicate HTML/meta tags from an On-Page crawling session. It delivers comprehensive SEO metrics, page optimization scores, structural validation checks, and load-time metrics for every duplicate resource identified.

### Important Parameters & Constraints

#### Task & Crawl Metadata
* **`tasks.id`** *(string, UUID)*: The unique identifier for the initiated crawl task.
* **`tasks.status_code`** *(integer)*: Generated task status code, constrained within the `10000-60000` range.
* **`result.crawl_progress`** *(string)*: Indicates crawl status; strictly returns `"in_progress"` or `"finished"`.
* **`result.items[].accumulator`** *(string)*: Contains the exact string value of the duplicated HTML/meta tag.

#### HTML Resource Metadata & Constraints
* **`resource_type`** *(string)*: Constrained to a value of `"html"`.
* **`onpage_score`** *(float)*: Page optimization score graded on a `0` to `100` scale.
* **`size`** *(integer)*: The total resource size measured in bytes.

#### Key Validation Checks
* **`checks.canonical`** *(boolean)*: Indicates if the page is canonical; many detailed checks (e.g., readability, character counts, meta-consistency) are conditionally available **only** if this parameter is `true`.
* **`checks.high_loading_time`** *(boolean)*: Evaluates to `true` if the page loading time exceeds `3 seconds`.
* **`checks.high_waiting_time`** *(boolean)*: Evaluates to `true` if the Time to First Byte (TTFB) exceeds `1.5 seconds`.
* **`checks.small_page_size`** *(boolean)*: Flags `true` if page size is smaller than `1024 bytes`.
* **`checks.large_page_size`** *(boolean)*: Flags `true` if page size exceeds `1 megabyte`.
