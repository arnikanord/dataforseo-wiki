---
type: Concept
title: Backlinks - Bulk backlinks - Live
description: Documentation for Backlinks - Bulk backlinks - Live
resource: https://docs.dataforseo.com/v3/backlinks/bulk_backlinks/live
tags: [backlinks, bulk_backlinks, live]
timestamp: 2026-07-05T18:56:50.733Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

This live API endpoint provides the total number of live backlinks pointing to specified domains, subdomains, and webpages. It allows you to retrieve referring link counts for multiple targets in a single request.

### **Important Parameters**

* **`targets`** *(array of strings, Required)*: The list of domains, subdomains, or webpage URLs to retrieve backlink data for. 
* **`tag`** *(string, Optional)*: A custom, user-defined task identifier with a maximum length of 255 characters.

### **Constraints**

* **Array Size Limit**: The `targets` array can contain a maximum of **1,000** elements.
* **Target Formatting**: 
  * Domains or subdomains must be specified **without** `https://` and `www.` (e.g., `forbes.com`).
  * Webpages must be specified as an absolute URL (e.g., `https://ahrefs.com/blog/`).
* **Rate Limits**: You can send up to **2,000 API calls per minute**, with a maximum of **30 simultaneous requests**.
* **Encoding**: All POST data must be sent in **JSON format** with **UTF-8 encoding**.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
