---
type: Concept
title: Overview
description: Documentation for Overview
resource: https://docs.dataforseo.com/v3
tags: [overview]
timestamp: 2026-07-05T17:09:29.235Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The DataForSEO API is a REST-based service designed to supply SEO software, data pipelines, and no-code automations with critical search engine metrics, keyword data, and on-page analysis. It supports integration across major programming languages with official client libraries, delivering default JSON responses with options for XML and HTML formats.

### Most Important Parameters & Constraints

*   **Data Encoding**: All payload data sent to the API must strictly use **UTF-8** encoding.
*   **Response Format Extension**: Responses are JSON by default. Appending `.xml` to the request URL changes the format to XML, and `.html` returns HTML-encoded results for supported endpoints.
*   **Rate Limits**: Endpoint-specific ceilings are managed per minute via HTTP response headers:
    *   `X-RateLimit-Limit`: The total request capacity allotted per minute.
    *   `X-RateLimit-Remaining`: The remaining number of requests allowed in the current one-minute window.
*   **Result Storage Limits**: 
    *   **Standard Method**: JSON results are stored for **30 days**.
    *   **Live Method**: JSON results are not stored (except for SERP API Live JSON results, which are stored for **30 days**).
    *   **HTML Results**: Stored for **7 days**.

<!-- AUTO:child-links -->
## Pages in this section

- [auth](auth.md)
- [ai optimization](ai_optimization/overview.md)
- [app data](app_data/overview.md)
- [appendix](appendix/index.md)
- [backlinks](backlinks/overview.md)
- [business data](business_data/overview.md)
- [content analysis](content_analysis/overview.md)
- [databases](databases/overview.md)
- [dataforseo labs](dataforseo_labs/overview.md)
- [dataforseo trends](dataforseo_trends/overview.md)
- [domain analytics](domain_analytics/overview.md)
- [keywords data](keywords_data/overview.md)
- [merchant](merchant/overview.md)
- [on page](on_page/overview.md)
- [serp](serp/overview.md)
<!-- /AUTO:child-links -->
