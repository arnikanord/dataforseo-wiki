---
type: Concept
title: On page - Links
description: Documentation for On page - Links
resource: https://docs.dataforseo.com/v3/on_page/links
tags: [on_page, links]
timestamp: 2026-07-05T18:48:10.614Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves a structured list of internal and external links (such as image, anchor, canonical, meta, alternate, and redirect types) identified on a monitored website. It allows users to filter, page, and segment links based on attributes like direction, dofollow status, and matching relative URLs.

### Important Parameters

| Parameter | Type | Required | Constraints | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | string | **Yes** | Valid task UUID | The unique ID of the On-Page task containing crawled data. |
| `page_from` | string | No | Relative URL only | Filters the results to only show links originating from this page. |
| `page_to` | string | No | Relative URL only | Filters the results to only show internal links pointing to this page. |
| `limit` | integer | No | Default: `100`, Max: `1000` | The maximum number of links to return in a single response. |
| `offset` | integer | No | Default: `0`, Max: `2000000` | Number of items to skip in the results array. |
| `filters` | array | No | Max: 8 conditions | Logical operators supported: `and`, `or`, and comparison operators like `=`, `regex`, `like`, `in`. |
| `search_after_token` | string | No | Must match previous parameters | Token utilized to safely paginate and fetch subsequent results exceeding `20,000` items. |
