---
type: Concept
title: Domain analytics - Whois - Overview
description: Documentation for Domain analytics - Whois - Overview
resource: https://docs.dataforseo.com/v3/domain_analytics/whois/overview
tags: [domain_analytics, whois, overview]
timestamp: 2026-07-05T18:31:21.947Z
---
<!-- AUTO:breadcrumbs -->
Up: [domain analytics overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Domain Analytics Whois API provides instant access to structured Whois records, backlink statistics, rankings, and traffic data for domains matching your specified criteria. It supports advanced real-time filtering, sorting, and pagination without requiring separate POST and GET requests.

### Important Parameters
* **`filters`** (array/string, optional): Highlights custom filtration criteria (e.g., domain registration dates, registrars) to narrow down the retrieved dataset.
* **`limit`** (integer, optional): Specifies the number of domain results to retrieve in a single response.
* **`offset`** (integer, optional): Sets the starting point in the dataset for pagination.
* **`order_by`** (array/string, optional): Defines the sorting parameters and direction for the returned results.

### Constraints
* **Rate Limit:** A maximum of 2,000 API calls per minute (contact support to increase this limit).
* **Retrieval Method:** Supports only the **Live** method, which delivers instant, real-time results directly in the initial response.

<!-- AUTO:child-links -->
## Pages in this section

- [filters](filters.md)
- [overview](overview/index.md)
<!-- /AUTO:child-links -->
