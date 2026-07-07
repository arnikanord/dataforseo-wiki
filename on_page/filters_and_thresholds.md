---
type: Concept
title: On page - Filters and thresholds
description: Documentation for On page - Filters and thresholds
resource: https://docs.dataforseo.com/v3/on_page/filters_and_thresholds
tags: [on_page, filters_and_thresholds]
timestamp: 2026-07-05T18:45:47.814Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API documentation provides the available query filters and operators for the DataForSEO On-Page API endpoints, including resources, pages, non-indexable content, links, pages by resource, keyword density, and uncrawlable resources. These filters enable developers to query and isolate specific crawl data based on resource type, meta check errors, SEO parameters, performance metrics, and content characteristics.

### Endpoint-Specific Filters

#### 1. [Resources Endpoint](https://docs.dataforseo.com/v3/on_page/resources/?php)
*   **`resource_type` (str):** Filters by resource type (`script`, `image`, `stylesheet`, `broken`). *Supported operators: `regex`, `not_regex`, `=`, `<>`, `like`, `not_like`, `match`, `not_match`*
*   **`url` (str):** Filters by resource URL path. *Supported operators: `regex`, `not_regex`, `=`, `<>`, `like`, `not_like`, `match`, `not_match`*
*   **`size` / `encoded_size` / `total_transfer_size` (num):** Filters by raw, encoded, or compressed resource size in bytes. *Supported operators: `<`, `<=`, `>`, `>=`, `=`, `<>`, `in`, `not_in`*
*   **`checks.is_broken` (bool):** Filters based on whether the resource returns a `404` status code. *Supported operators: `=`, `<>`*

#### 2. [Pages Endpoint](https://docs.dataforseo.com/v3/on_page/pages/?php) & [Pages by Resource Endpoint](https://docs.dataforseo.com/v3/on_page/page_by_resource/?php)
*   **`resource_type` (str):** Type of returned page (`html`, `broken`, `redirect`). *Supported operators: `regex`, `not_regex`, `=`, `<>`, `like`, `not_like`, `match`, `not_match`*
*   **`meta.title` / `meta.description` (str):** Plain text filtering of page titles and description tags. *Supported operators: `regex`, `not_regex`, `=`, `<>`, `like`, `not_like`, `match`, `not_match`*
*   **`onpage_score` (num):** Filter based on page optimization on a scale from 0 to 100. *Supported operators: `<`, `<=`, `>`, `>=`, `=`, `<>`, `in`, `not_in`*
*   **`checks.seo_friendly_url` (bool):** Identifies if a URL complies with character limits, structure, and dynamic parameter limits. *Supported operators: `=`, `<>`*
*   **Page Timings (num):** Includes Core Web Vitals and TTFB metrics such as `page_timing.largest_contentful_paint`, `page_timing.time_to_interactive`, and `page_timing.waiting_time`. *Supported operators: `<`, `<=`, `>`, `>=`, `=`, `<>`, `in`, `not_in`*

#### 3. [Non-Indexable Endpoint](https://docs.dataforseo.com/v3/on_page/non_indexable/?php)
*   **`reason` (str):** The blockade reason (`robots_txt`, `meta_tag`, `http_header`, `attribute`, `too_many_redirects`). *Supported operators: `regex`, `not_regex`, `=`, `<>`, `like`, `not_like`, `match`, `not_match`*
*   **`url` (str):** The non-indexable target URL. *Supported operators: `regex`, `not_regex`, `=`, `<>`, `like`, `not_like`, `match`, `not_match`*

#### 4. [Links Endpoint](https://docs.dataforseo.com/v3/on_page/links/?php)
*   **`type` (str):** Filters link type (`anchor`, `image`, `link`, `canonical`, `meta`, `alternate`). *Supported operators: `regex`, `not_regex`, `=`, `<>`, `like`, `not_like`, `match`, `not_match`*
*   **`direction` (str):** Identifies link target grouping (`internal`, `external`). *Supported operators: `regex`, `not_regex`, `=`, `<>`, `like`, `not_like`, `match`, `not_match`*
*   **`dofollow` (bool):** Verifies if link lacks the `rel="nofollow"` attribute. *Supported operators: `=`, `<>`*

#### 5. [Keyword Density Endpoint](https://docs.dataforseo.com/v3/on_page/keyword_density/?bash)
*   **`keyword` (str):** The targeted string discovered on page elements. *Supported operators: `regex`, `not_regex`, `=`, `<>`, `like`, `not_like`, `match`, `not_match`*
*   **`frequency` (num):** Total count of occurrences. *Supported operators: `<`, `<=`, `>`, `>=`, `=`, `<>`, `in`, `not_in`*
*   **`density` (num):** Ratio calculation of target keyword instances compared to overall word count. *Supported operators: `<`, `<=`, `>`, `>=`, `=`, `<>`, `in`, `not_in`*

#### 6. [Uncrawlable Resources Endpoint](https://docs.dataforseo.com/v3/on_page/uncrawlable_resources/)
*   **`reason` (str):** Reason for crawling failure (`content_type_inconsistency`). *Supported operators: `regex`, `not_regex`, `=`, `<>`, `like`, `not_like`, `match`, `not_match`*
*   **`meta.content_type` (str):** Discovered mime type of the target un-parsable resource. *Supported operators: `regex`, `not_regex`, `=`, `<>`, `like`, `not_like`, `match`, `not_match`*

### Constraints & Operator Matrix
*   **String / Text Parameters:** Use operators `regex`, `not_regex`, `=`, `<>`, `like`, `not_like`, `match`, `not_match`.
*   **Numeric / Time Parameters:** Use operators `<`, `<=`, `>`, `>=`, `=`, `<>`, `in`, `not_in`. Time must be structured in UTC format: `"yyyy-mm-dd hh-mm-ss +00:00"`.
*   **Boolean Parameters:** Use operators `=`, `<>`. Boolean values must be passed as `"true"` or `"false"` strings inside request bodies.
*   **Array Parameters:** Use the custom `has` operator (e.g., matching strings inside `meta.duplicate_meta_tags`).
