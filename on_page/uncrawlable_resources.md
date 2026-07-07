---
type: Concept
title: On page - Uncrawlable resources
description: Documentation for On page - Uncrawlable resources
resource: https://docs.dataforseo.com/v3/on_page/uncrawlable_resources
tags: [on_page, uncrawlable_resources]
timestamp: 2026-07-05T18:47:26.416Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

# Uncrawlable Resources API

This endpoint retrieves a list of website resources that could not be crawled due to content type inconsistencies, meaning the HTTP response header's content type does not match how the resource is referenced in the page HTML. Only resources returning a `200` HTTP status code are checked for these discrepancies.

## Important Parameters & Constraints

### Request Post Data (JSON Array of Objects)

*   **`id`** (string) — **Required**. The unique identifier of the initiated On-Page task.
*   **`limit`** (integer) — *Optional*. The maximum number of returned resources. Default is `100`; maximum value is `1000`.
*   **`offset`** (integer) — *Optional*. The offset in the results array. Default is `0`; maximum value is `2,000,000`.
*   **`order_by`** (array of strings) — *Optional*. Rules for sorting results. Supports a maximum of **3 sorting rules** (e.g., `["meta.content_type,asc", "fetch_time,desc"]`).
*   **`filters`** (array) — *Optional*. Rules for filtering returned resources. Supports a maximum of **8 filters separated by logical operators** (`and`, `or`), with operators such as `=`, `<>`, `like`, and `regex`.
