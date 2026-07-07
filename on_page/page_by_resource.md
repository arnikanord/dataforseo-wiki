---
type: Concept
title: On page - Page by resource
description: Documentation for On page - Page by resource
resource: https://docs.dataforseo.com/v3/on_page/page_by_resource
tags: [on_page, page_by_resource]
timestamp: 2026-07-05T18:47:06.017Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint returns detailed on-page SEO, performance, and content diagnostics for scanned HTML resources. It delivers critical page speed times, accessibility warnings, and comprehensive SEO checks ranging from metadata validation to link and canonical structures.

### Key Parameters & Constraints

*   **`tasks`** (array): Contains tasks details; each task specifies its processing status code (ranging between `10000-60000`) and metadata.
*   **`items`** (array): Lists returned resource schemas; for `'html'` resources, it validates typical page structures.
*   **`onpage_score`** (float): A normalized optimization rating rated on a 100-point scale.
*   **`checks`** (object): Boolean flags indicating common SEO failures (e.g., `is_broken`, `canonical_chain`, `high_loading_time` if load speed > 3s, or `high_waiting_time` if TTFB > 1.5s).
*   **`page_timing`** (object): Real-time Core Web Vitals and network speeds (e.g., `largest_contentful_paint`, `first_input_delay`, and `time_to_interactive` in milliseconds).
