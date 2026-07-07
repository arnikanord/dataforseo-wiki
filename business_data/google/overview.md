---
type: Concept
title: Business data - Google - Overview
description: Documentation for Business data - Google - Overview
resource: https://docs.dataforseo.com/v3/business_data/google/overview
tags: [business_data, google, overview]
timestamp: 2026-07-05T19:19:51.218Z
---
<!-- AUTO:breadcrumbs -->
Up: [business data overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Business Data API retrieves public information about business entities from Google Search, Google Hotels, and Google My Business. It provides access to five specialized endpoints covering hotel searches/info, My Business profile details, GMB posts, and customer reviews.

### Key Parameters
* **`cid`** / **`hotel_identifier`**: Unique identifiers and coordinates used to specify the target business entity or hotel.
* **`location`**: Parameter to specify the geographic location for localized search engine emulation.
* **`language`**: Parameter to define the language of the returned search results.
* **`pingback_url`** / **`postback_url`**: Optional callback URLs used in the Standard method to notify or deliver results once the task is completed.

### Constraints
* **Rate Limits**: Maximum of 2,000 combined POST and GET API calls per minute, with a limit of 100 tasks per individual POST request.
* **Personalization**: Returned data ignores Google's user preferences, cookies, search history, and personalized search factors.

<!-- AUTO:child-links -->
## Pages in this section

- [languages](languages.md)
- [locations](locations.md)
- [extended reviews](extended_reviews/index.md)
- [hotel info](hotel_info/index.md)
- [hotel searches](hotel_searches/index.md)
- [my business info](my_business_info/index.md)
- [my business updates](my_business_updates/index.md)
- [questions and answers](questions_and_answers/index.md)
- [reviews](reviews/index.md)
<!-- /AUTO:child-links -->
