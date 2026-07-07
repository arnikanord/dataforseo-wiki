---
type: Concept
title: Serp - Yahoo - Overview
description: Documentation for Serp - Yahoo - Overview
resource: https://docs.dataforseo.com/v3/serp/yahoo/overview
tags: [serp, yahoo, overview]
timestamp: 2026-07-05T17:50:55.517Z
---
<!-- AUTO:breadcrumbs -->
Up: [serp overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Yahoo SERP API delivers highly accurate Yahoo search engine results tailored to specific keywords, locations, languages, and device types while ignoring user-specific personalization factors. It supports both real-time data retrieval via the Live method and asynchronous processing via the Standard method with optional postback/pingback notifications.

### Important Parameters
* **`keyword`** *(Required)*: The specific search term for which you want to retrieve SERP results.
* **`location`** *(Required)*: The target geographical location parameter to emulate local search results.
* **`language`** *(Required)*: The target language parameter for the search query.
* **`device`** *(Optional)*: Specifies the device type for the search simulation (`Desktop` or `Mobile`).
* **`os`** *(Optional)*: Specifies the operating system (`iOS` or `Android` for mobile; `Windows` or `macOS` for desktop).
* **`depth`** *(Optional)*: Specifies the number of results to retrieve; increasing this value past the default (typically 10) increases the cost of the task.
* **`pingback_url` / `postback_url`** *(Optional)*: Webhook URLs used in the Standard method to notify or deliver results once the task is completed.

### Constraints
* **Rate Limits**: Users can send a collective maximum of 2,000 POST and GET API calls per minute, with each POST payload capped at 100 tasks.
* **Function Restrictions**: 
  * The *Regular* function returns up to 100 organic results but excludes rich/extra SERP elements.
  * The *Advanced* function returns only the top 10 search results but includes a complete overview of featured snippets and other extra SERP elements.
* **Billing Constraints**: Query costs scale based on the execution method (Live is more expensive than Standard), chosen priority (High vs. Normal), and requested result `depth`.

<!-- AUTO:child-links -->
## Pages in this section

- [languages](languages.md)
- [locations](locations.md)
- [organic](organic/index.md)
<!-- /AUTO:child-links -->
