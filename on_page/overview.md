---
type: Concept
title: On page - Overview
description: Documentation for On page - Overview
resource: https://docs.dataforseo.com/v3/on_page/overview
tags: [on_page, overview]
timestamp: 2026-07-05T18:45:21.112Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The OnPage API is a customizable crawling engine designed to audit and extract website performance, SEO, and technical health data. It allows developers to crawl websites asynchronously or perform live single-page scans to retrieve detailed metrics like keyword density, core web vitals, and HTML structures.

### Key Parameters

*   **`domain` / `url`** *(string, Required)*: The starting target domain name or specific URL to initiate the crawl.
*   **`max_number_of_pages`** *(integer, Required)*: The maximum limit of pages the crawler should process for the task.
*   **`checks_threshold`** *(object, Optional)*: Custom threshold values used to override default validation rules in responses.
*   **`custom_js`** *(string, Optional)*: Custom JavaScript code to execute during page crawling.
*   **`enable_javascript`** *(boolean, Optional)*: Enables execution of built-in JavaScript rules on crawled pages.
*   **`enable_browser_rendering`** *(boolean, Optional)*: Enables full browser rendering to measure metrics like Core Web Vitals.
*   **`load_resources`** *(boolean, Optional)*: Retrieves and checks external page resources like images, stylesheets, and scripts.
*   **`store_raw_html`** *(boolean, Optional)*: Instructs the system to store raw HTML, which can be retrieved through a designated endpoint.
*   **`pingback_url`** *(string, Optional)*: Webhook URL to receive a notification once the crawling task is complete.

### Constraints & Limits

*   **API Rate Limit (Task Post):** Maximum of 2,000 API calls per minute, with a payload limit of 100 tasks per POST request. 
*   **Live Methods Rate Limit:** The `Instant Pages` and `Page Screenshot` endpoints allow up to 2,000 requests per minute, with a maximum of 20 tasks per request.
*   **Simultaneous Requests:** A maximum of 30 simultaneous active requests is allowed.
*   **Task Structure Recommendation:** To avoid system overload (4xx/5xx errors), it is recommended to send only one task per POST call for standard endpoints (excluding Live endpoints).

<!-- AUTO:child-links -->
## Pages in this section

- [content parsing](content_parsing.md)
- [duplicate content](duplicate_content.md)
- [duplicate tags](duplicate_tags.md)
- [filters and thresholds](filters_and_thresholds.md)
- [force stop](force_stop.md)
- [instant pages](instant_pages.md)
- [keyword density](keyword_density.md)
- [links](links.md)
- [microdata](microdata.md)
- [non indexable](non_indexable.md)
- [page by resource](page_by_resource.md)
- [page screenshot](page_screenshot.md)
- [pages](pages.md)
- [raw html](raw_html.md)
- [redirect chains](redirect_chains.md)
- [resources](resources.md)
- [summary](summary.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
- [uncrawlable resources](uncrawlable_resources.md)
- [waterfall](waterfall.md)
- [content parsing](content_parsing/index.md)
- [lighthouse](lighthouse/overview.md)
<!-- /AUTO:child-links -->
