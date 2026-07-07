---
type: Concept
title: On page - Pages
description: Documentation for On page - Pages
resource: https://docs.dataforseo.com/v3/on_page/pages
tags: [on_page, pages]
timestamp: 2026-07-05T18:46:55.720Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

This API returns detailed audit data for crawled pages, categorized by resource types such as `html`, `broken`, `redirect`, or other sub-resources like scripts, images, and stylesheets. It provides metrics on on-page SEO factors, site readability, loading performance, resource errors, and validation checks.

### Key Parameters and Constraints

#### Core Task Response Parameters
* **`id`** *(string, Required)*: A unique task identifier generated in the standard UUID format.
* **`status_code`** *(integer)*: System and task status codes ranging from `10000` to `60000`.
* **`crawl_progress`** *(string)*: Indicates the progression status of the crawl session. Allowed values are `in_progress` and `finished`.
* **`resource_type`** *(string)*: Categorizes the crawled resource. Allowed values include `html`, `broken`, `redirect`, `script`, `image`, and `stylesheet`.

#### Content & SEO Indicators
* **`onpage_score`** *(float)*: An overall optimization score ranging from `0` to `100` based on identified critical issues and warnings.
* **`consistency metrics`** *(float)*: Values representing title, description, or keyword consistency with page content, bounded between `0` and `1`.

#### Validation & Error Parsing
* **`error status_code`** *(integer)*: Categorized parser errors: `0` (Unidentified), `501` (HTML), `1501` (JS), `2501` (CSS), or `3501-3504` (Image issues).
* **`warning status_code`** *(integer)*: Validation warnings: `1` (Nesting > 60 child tags), `2` (DOM > 1500 nodes), or `3` (HTML depth > 32 tags).
* **`accept_type`** *(string)*: Indicates the expected format of broken resources. Allowed values: `any`, `none`, `image`, `sitemap`, `robots`, `script`, `stylesheet`, `redirect`, `html`, `text`, `other`, `font`.
