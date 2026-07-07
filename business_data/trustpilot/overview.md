---
type: Concept
title: Business data - Trustpilot - Overview
description: Documentation for Business data - Trustpilot - Overview
resource: https://docs.dataforseo.com/v3/business_data/trustpilot/overview
tags: [business_data, trustpilot, overview]
timestamp: 2026-07-05T19:28:01.312Z
---
<!-- AUTO:breadcrumbs -->
Up: [business data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Trustpilot Overview API allows users to retrieve public details and review data for business entities listed on Trustpilot. By specifying a search keyword or a target business domain, users can extract comprehensive business profiles, ratings, review content, timelines, and reviewer information.

### Important Parameters

#### Trustpilot Search (Task POST)
*   `keyword` (string, *Required*): The search term used to find business entities. Must indicate a business category (e.g., `"restaurant"`) or a company name (e.g., `"taco bell"`).

#### Trustpilot Reviews (Task POST)
*   `domain` (string, *Required*): The specific domain identifying the business entity on Trustpilot, extracted from the business's Trustpilot URL (e.g., `"www.thepearlsource.com"`).

#### Delivery & Notification Options
*   `postback_url` (string, *Optional*): The URL to which the system will automatically send the results once the task is completed.
*   `pingback_url` (string, *Optional*): The URL to which the system will send a notification once the task is ready for retrieval.

---

### Constraints
*   **Rate Limits**: A maximum of 2,000 total POST and GET API calls per minute is allowed. 
*   **Payload Limits**: Each POST call can contain a maximum of 100 tasks.
*   **Input Accuracy**: The `domain` parameter must exactly match the registered domain name used in the target business's Trustpilot profile URL to successfully retrieve reviews.

<!-- AUTO:child-links -->
## Pages in this section

- [reviews](reviews/index.md)
- [search](search/index.md)
<!-- /AUTO:child-links -->
