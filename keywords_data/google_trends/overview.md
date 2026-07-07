---
type: Concept
title: Keywords data - Google trends - Overview
description: Documentation for Keywords data - Google trends - Overview
resource: https://docs.dataforseo.com/v3/keywords_data/google_trends/overview
tags: [keywords_data, google_trends, overview]
timestamp: 2026-07-05T18:23:15.913Z
---
<!-- AUTO:breadcrumbs -->
Up: [keywords data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Trends API provides data on the relative popularity of keywords, related topics, and queries over time or by location, mimicking the Google Trends 'Explore' service. It supports both real-time data retrieval via a Live method and postponed retrieval using a Standard POST/GET request workflow across multiple search channels like Google Search, News, Images, Shopping, and YouTube.

### Important Parameters
*   **Keywords:** The targeted terms to retrieve popularity data for.
*   **Search Channels:** Datasources to query (Google Search, Google News, Google Images, Google Shopping, and YouTube).
*   **`postback_url` / `pingback_url`:** Optional callback URLs used in the Standard method to receive notifications or payload data upon task completion. 

### Constraints
*   **Keyword Comparison Limit:** You can compare a maximum of five keywords on a relative scale per request.
*   **Rate Limit:** You are restricted to a maximum of 2,000 API calls per minute.

<!-- AUTO:child-links -->
## Pages in this section

- [categories](categories.md)
- [languages](languages.md)
- [locations](locations.md)
- [explore](explore/index.md)
<!-- /AUTO:child-links -->
