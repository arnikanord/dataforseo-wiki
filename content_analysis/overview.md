---
type: Concept
title: Content analysis - Overview
description: Documentation for Content analysis - Overview
resource: https://docs.dataforseo.com/v3/content_analysis/overview
tags: [content_analysis, overview]
timestamp: 2026-07-05T18:58:22.621Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Content Analysis API is a robust brand monitoring and sentiment analysis tool designed to discover and analyze keyword or brand citations across the web. Using a real-time "Live" data retrieval method, it evaluates text for neutral, positive, or negative sentiments as well as specific emotional connotations like anger, happiness, and sadness.

### Core Parameters

*   **Keyword / Target Brand**: The primary search term used to query and discover citations.
*   **Filters**: Custom rules applied to filter and refine the retrieved citation dataset.
*   **Sorting Parameters**: Rules designated to order the returned search results.
*   **Results Limit**: Specifies the number of citation results to retrieve per request.

### Constraints

*   **HTTP Method Constraint**: Only supports the **Live** method (instant results) and does not support asynchronous POST/GET request queuing.
*   **Rate Limit**: Standard usage is restricted to a maximum of **2,000 API calls per minute** (can be raised upon request).

<!-- AUTO:child-links -->
## Pages in this section

- [categories](categories.md)
- [filters](filters.md)
- [languages](languages.md)
- [locations](locations.md)
- [category trends](category_trends/index.md)
- [phrase trends](phrase_trends/index.md)
- [rating distribution](rating_distribution/index.md)
- [search](search/index.md)
- [sentiment analysis](sentiment_analysis/index.md)
- [summary](summary/index.md)
<!-- /AUTO:child-links -->
