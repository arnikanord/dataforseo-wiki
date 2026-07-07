---
type: Concept
title: On page - Duplicate content
description: Documentation for On page - Duplicate content
resource: https://docs.dataforseo.com/v3/on_page/duplicate_content
tags: [on_page, duplicate_content]
timestamp: 2026-07-05T18:47:55.707Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### API Description
This API endpoint returns detailed on-page diagnostic data and identical content analysis for crawled web pages. It evaluates technical parameters, load speed, SEO-friendliness, and calculates content similarity scores to detect duplicate pages within a domain.

---

### Key Parameters and Constraints

#### 1. Task & Request Parameters
*   **`id`** *(string, UUID)*: Unique task identifier.
*   **`similarity`** *(integer)*: Content similarity score ranging from `0` to `10`. By default, pages with a score of `6` or higher are flagged as duplicates.
*   **`max_crawl_pages`** *(integer)*: The maximum limit of pages allowed to be crawled during the session.

#### 2. Crawl & Page Metadata
*   **`crawl_progress`** *(string)*: Indicates crawl status. Allowed values: `in_progress`, `finished`.
*   **`resource_type`** *(string)*: Hardcoded value of `‘html’` for the target resource.
*   **`status_code`** *(integer)*: Page HTTP status code; tasks return a custom status code between `10000` and `60000`.
*   **`onpage_score`** *(float)*: Optimization index graded on a scale of `0` to `100`.

#### 3. On-Page SEO & Usability Checks (Boolean flags)
*   **`is_broken`**: `true` if the page responds with an HTTP status code `< 200` or `> 400`.
*   **`low_character_count`** / **`high_character_count`**: Triggers based on page content length constraints (less than `1,024` or more than `256,000` characters, respectively). Only evaluated when the `canonical` check is `true`.
*   **`small_page_size`** / **`large_page_size`**: Triggers if the page file size is under `1,024 bytes` or exceeds `1 MB`.
*   **`irrelevant_description`** / **`irrelevant_title`**: Flags if metatags fall below relevance consistency thresholds of `0.2` and `0.3` respectively.
