---
type: Concept
title: Business data - Overview
description: Documentation for Business data - Overview
resource: https://docs.dataforseo.com/v3/business_data/overview
tags: [business_data, overview]
timestamp: 2026-07-05T19:18:41.116Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Business Data API retrieves publicly available organization information, reviews, and business listings from popular platforms like Google, Trustpilot, Tripadvisor, and social media. It supports both the "Live" method for real-time data delivery and the asynchronous "Standard" method using POST/GET requests with optional webhook notifications.

### Important Parameters
* **`pingback_url`** (string, optional): A webhook URL where the system sends a notification once the data retrieval task is completed.
* **`postback_url`** (string, optional): A webhook URL where the system automatically delivers the completed task results.
* **`id`** (string, required for GET): The unique task identifier used to retrieve results when using the Standard method.

### Constraints
* **Rate Limit:** A maximum of 2,000 API calls per minute is allowed, with limit increases available upon request.
* **Workflow Constraints:** Under the Standard method, tasks must be registered via a POST request before their results can be collected using a GET request or a "Tasks Ready" endpoint check.

<!-- AUTO:child-links -->
## Pages in this section

- [business listings](business_listings/overview.md)
- [google](google/overview.md)
- [social media](social_media/overview.md)
- [tripadvisor](tripadvisor/overview.md)
- [trustpilot](trustpilot/overview.md)
<!-- /AUTO:child-links -->
