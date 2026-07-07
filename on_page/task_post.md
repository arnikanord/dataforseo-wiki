---
type: API Endpoint
title: On page - Task post
description: Documentation for On page - Task post
resource: https://docs.dataforseo.com/v3/on_page/task_post
tags: [on_page, task_post]
timestamp: 2026-07-05T18:46:06.110Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

This API endpoint configures and initiates a comprehensive crawl audit of a specified domain to analyze OnPage SEO metrics, structure, and content checks. It allows for deep customization of crawler behavior, including JavaScript execution, sitemap parsing, custom user agents, and localized spelling checks.

### Important Parameters & Constraints

*   **`target` (String) `[Required]`**: The domain name to audit, specified without `https://` or `www.` (e.g., `dataforseo.com`).
*   **`max_crawl_pages` (Integer) `[Required]`**: The maximum number of pages to crawl. Setting this to `1` automatically disables sitewide checks unless `force_sitewide_checks` is explicitly set to `true`.
*   **`priority_urls` (Array of Strings) `[Optional]`**: Up to 20 absolute URLs belonging to the target domain that will bypass the normal queue and crawl first. 
*   **`enable_browser_rendering` (Boolean) `[Optional]`**: Set to `true` to emulate browser rendering and capture Core Web Vitals (FID, CLS, LCP). This requires both `enable_javascript` and `load_resources` to be set to `true` and incurs extra charges.
*   **`custom_js` (String) `[Optional]`**: Custom JavaScript to execute on crawled pages. Constraints require the script to be under 2000 characters with a maximum execution time of 700 ms.
*   **Subdomain Filtering** (`allow_subdomains`, `allowed_subdomains`, `disallowed_subdomains`): Control subdomain crawling behavior. If `allow_subdomains` is `false`, you can specify specific subdomains in `allowed_subdomains`. If `allow_subdomains` is `true`, exclusions can be specified in `disallowed_subdomains`.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
