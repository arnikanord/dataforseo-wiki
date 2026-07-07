---
type: Concept
title: Business data - Google - Questions and answers - Live
description: Documentation for Business data - Google - Questions and answers - Live
resource: https://docs.dataforseo.com/v3/business_data/google/questions_and_answers/live
tags: [business_data, google, questions_and_answers, live]
timestamp: 2026-07-05T19:27:56.011Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint provides real-time, geotargeted questions and answers associated with a specific business entity listed on Google My Business. By specifying a business name, `cid`, or `place_id`, you can retrieve comprehensive data including full-text inquiries, response details, and publisher metadata.

---

### Important Parameters

* **`keyword`** *(string, Required)*: The name of the local establishment (up to 700 characters). You can also pass a Google-defined unique business identifier using the `cid:id` or `place_id:id` formats.
* **Location Parameters** *(Required - must choose exactly one option)*:
  * **`location_name`** *(string)*: Full name of the target search location (e.g., `"Los Angeles,California,United States"`).
  * **`location_code`** *(integer)*: Unique geographic location code (e.g., `2840`).
  * **`location_coordinate`** *(string)*: GPS coordinates formatted as `"latitude,longitude,radius"` (e.g., `"53.476225,-2.243572,200"`).
* **Language Parameters** *(Required - must choose exactly one option)*:
  * **`language_name`** *(string)*: Full name of the target language (e.g., `"English"`).
  * **`language_code`** *(string)*: Two-letter language code (e.g., `"en"`).
* **`depth`** *(integer, Optional)*: The number of results to parse from the search engine. Defaults to `20` (max limit is `100`).

---

### Constraints

* **Rate Limits**: A maximum of 2,000 API calls per minute is allowed. 
* **Batch Size**: Each POST request can contain a maximum of 100 task objects; exceeding this limit will trigger a `40006` error.
* **Pricing & Billing**: Accounts are billed for every block of 20 questions returned. Each question items payload returns a maximum of 5 answers.
* **Payload Encoding**: All POST data must be sent in UTF-8 encoded JSON format.

<!-- AUTO:sibling-links -->
## Related methods

- [task get](task_get.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
