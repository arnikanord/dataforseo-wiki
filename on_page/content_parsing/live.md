---
type: Concept
title: On page - Content parsing - Live
description: Documentation for On page - Content parsing - Live
resource: https://docs.dataforseo.com/v3/on_page/content_parsing/live
tags: [on_page, content_parsing, live]
timestamp: 2026-07-05T18:50:24.728Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint parses the content of a specified web page to return structured data, including headings, text blocks, link URLs, and tables. It helps extract key elements and segment page data into primary and secondary content areas in real-time.

---

### Important Parameters

* **`url`** *(string, Required)*
  The absolute URL of the target web page to crawl and parse.
* **`enable_javascript`** *(boolean, Optional)*
  Instructs the crawler to execute JavaScript scripts on the page; setting this to `true` incurs additional charges.
* **`enable_browser_rendering`** *(boolean, Optional)*
  Emulates full browser rendering to retrieve Core Web Vitals. To use this, both `enable_javascript` and `load_resources` must also be set to `true`.
* **`browser_preset`** *(string, Optional)*
  Applies preset screen resolution settings. Allowed values: `desktop`, `mobile`, `tablet`.
* **`markdown_view`** *(boolean, Optional)*
  When set to `true`, returns a simplified representation of the parsed page content formatted as Markdown.

---

### Constraints

* **Browser Parameters:** Individual custom dimensions (`browser_screen_width`, `browser_screen_height`, and `browser_screen_scale_factor`) are ignored if `browser_preset` is defined.
* **Custom Dimensions Limits:** Custom width and height values must be integers between **240** and **9999** pixels. Scale factor must be a float between **0.5** and **3.0**.
* **Dependent Settings:** Using the `enable_xhr` or custom browser dimensions requires `enable_javascript` to be set to `true`.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
