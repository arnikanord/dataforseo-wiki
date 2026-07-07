---
type: Concept
title: On page - Instant pages
description: Documentation for On page - Instant pages
resource: https://docs.dataforseo.com/v3/on_page/instant_pages
tags: [on_page, instant_pages]
timestamp: 2026-07-05T18:50:47.212Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API returns comprehensive on-page audit data for crawled web resources by delivering real-time metric diagnostics on performance, SEO friendliness, content structure, and page speed. The payload structure dynamically adapts to return distinct parameters based on whether the analyzed resource is an `html` page, a `broken` link, a `redirect` record, or structured file `resources` (such as scripts, images, and stylesheets).

---

### Important Key Parameters

#### Response Control & Meta
* **`tasks` (array)**: Contains the task-level objects structured dynamically to evaluate target URLs.
* **`result` (array)**: Array of crawled dataset insights matching the execution state.
* **`items` (array)**: Core dataset containing audit objects categorized by `resource_type`.

#### Resource Type: `html` (Key Metrics)
* **`resource_type` (string)**: Set to `'html'`.
* **`onpage_score` (float)**: General SEO optimization rating scored on a 100-point scale.
* **`meta` (object)**: Contains critical HTML headers, content-to-metadata consistency indexes, open-graph/social tags, and `spell` (hunspell) diagnostic payloads.
* **`page_timing` (object)**: Houses critical Core Web Vitals including performance statistics like `largest_contentful_paint` (LCP), `first_input_delay` (FID), and user responsiveness metrics.
* **`checks` (object)**: Set of booleans detecting architectural discrepancies (e.g., `high_waiting_time`, `no_h1_tag`, `is_redirect`, `irrelevant_title`).

#### Resource Type: `broken` / `redirect`
* **`resource_type` (string)**: Set to `'broken'` or `'redirect'`.
* **`location` (string)**: Target redirection URL path.
* **`accept_type` (string)**: Original expected format of a identified resource error block.

---

### Constraints & Validation Rules

* **Formatting**: Timestamp headers (`fetch_time`, `last_modified`) adhere strictly to the UTC `"yyyy-mm-dd hh-mm-ss +00:00"` structure.
* **Limits & Thresholds**:
  * Warnings trigger if the DOM tree contains overhead limits (`> 1500` nodes), tag nesting levels exceed depth limits (`> 32` tags), or single nodes host child components above density parameters (`> 60`).
  * Page `size` warnings flag on entities larger than `3 MB` (`size_greater_than_3mb: true`) or lighter than `1024 bytes` (`small_page_size: true`).
  * Relevancy indices (`title_to_content_consistency`, `description_to_content_consistency`) are floats bound strictly between `0` and `1`.
* **Scope Limits**: Many diagnostic boolean checks inside the `checks` payload are strictly null/unavailable unless the page target is verified as canonical (`canonical` check set to `true`).
