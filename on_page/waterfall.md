---
type: Concept
title: On page - Waterfall
description: Documentation for On page - Waterfall
resource: https://docs.dataforseo.com/v3/on_page/waterfall
tags: [on_page, waterfall]
timestamp: 2026-07-05T18:49:00.712Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### OnPage API Waterfall

The OnPage API Waterfall endpoint delivers detailed page speed insights, tracking milestones like connection times, resource load sequences, and rendering metrics. It is designed to help developers build performance monitoring tools and page speed tests.

#### Endpoint
`POST https://api.dataforseo.com/v3/on_page/waterfall`

#### Principal Parameters & Constraints

*   **`id`** *(string, Required)*: The unique ID of the crawling task previously obtained from the Task POST endpoint.
*   **`url`** *(string, Required)*: The specific webpage URL you wish to retrieve waterfall timing and resource metrics for.
*   **`tag`** *(string, Optional)*: A user-defined identifier used to match the request with the response payload. It has a strict maximum limit of **255 characters**.
