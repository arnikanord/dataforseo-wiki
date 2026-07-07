---
type: Concept
title: Keywords data - Bing - Keywords for site - Live
description: Documentation for Keywords data - Bing - Keywords for site - Live
resource: https://docs.dataforseo.com/v3/keywords_data/bing/keywords_for_site/live
tags: [keywords_data, bing, keywords_for_site, live]
timestamp: 2026-07-05T18:18:45.420Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This Live endpoint retrieves a list of up to 3,000 highly relevant keywords for a specified domain or URL, complete with historical search volume, search trends, CPC, and competition levels. Since it operates as a live method, it returns these metrics in real-time within a single request, eliminating the need to separate POST and GET requests.

---

### Important Parameters

#### Required Parameters
*   `target` (string): The domain name or URL of the target website.
*   **Location Identifier** (Must specify exactly one of the following):
    *   `location_name` (string): Full name of the search engine location (e.g., `"United States"`).
    *   `location_code` (integer): Search engine location code (e.g., `2840`).
    *   `location_coordinate` (string): Latitude and longitude coordinates (e.g., `"52.6178549,-155.352142"`).
*   **Language Identifier** (Must specify exactly one of the following):
    *   `language_name` (string): Full name of the language; supported values: `English`, `French`, `German`.
    *   `language_code` (string): Language code; supported values: `en`, `fr`, `de`.

#### Key Optional Parameters
*   `keywords_negative` (array): List of up to 200 terms to exclude from the results.
*   `device` (string): Device type filter; allowed values: `all` (default), `desktop`, `mobile`, `tablet`.
*   `date_from` / `date_to` (string): Time range specified in `"yyyy-mm-dd"` format; historical data is accessible up to 24 months back.
*   `sort_by` (string): Sort order parameter; allowed values: `relevance` (default), `search_volume`, `cpc`, `competition`.

---

### Constraints
*   **Request Volume:** Supports up to 2,000 API calls per minute.
*   **Output Limit:** A single request returns a maximum of 3,000 keyword suggestions.
*   **Data Formats:** Task configurations and payloads must be sent as JSON arrays formatted in UTF-8.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
