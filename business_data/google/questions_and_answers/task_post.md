---
type: API Endpoint
title: Business data - Google - Questions and answers - Task post
description: Documentation for Business data - Google - Questions and answers - Task post
resource: https://docs.dataforseo.com/v3/business_data/google/questions_and_answers/task_post
tags: [business_data, google, questions_and_answers, task_post]
timestamp: 2026-07-05T19:27:17.511Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint allows you to set up tasks to retrieve a detailed overview of questions and answers associated with a specific local business listed on Google My Business. It delivers comprehensive data, including question and answer text, timestamps, and user metadata for a selected location and language.

---

### Important Parameters

| Parameter | Type | Required / Optional | Description |
| :--- | :--- | :--- | :--- |
| **`keyword`** | `string` | **Required** | The name of the local establishment (up to 700 characters). Can also accept a Google-defined `cid` or `place_id`. |
| **`location_name`** | `string` | **Required** *(if no code/coordinate)* | Full name of the search engine location (e.g., `"London,England,United Kingdom"`). |
| **`location_code`** | `integer` | **Required** *(if no name/coordinate)* | Search engine location code (e.g., `2840`). |
| **`location_coordinate`** | `string` | **Required** *(if no name/code)* | GPS coordinates formatted as `"latitude,longitude,radius"`. |
| **`language_name`** | `string` | **Required** *(if no code)* | Full name of the search engine language (e.g., `"English"`). |
| **`language_code`** | `string` | **Required** *(if no name)* | Search engine language code (e.g., `"en"`). |
| **`depth`** | `integer` | *Optional* | Number of question rows to parse. Default is `20`; maximum is `700`. |
| **`postback_url`** | `string` | *Optional* | The URL where the compressed results (gzip) will be sent via POST upon task completion. |
| **`pingback_url`** | `string` | *Optional* | The URL notified via a GET request once the task is completed. |

---

### Constraints & Limitations

* **Format:** All POST data must be sent in JSON format (UTF-8 encoding).
* **Rate Limits:** Maximum of **2,000 API calls per minute**, with each POST request containing no more than **100 tasks**. Sending more than 100 tasks per call returns a `40006` error.
* **Network Timeout:** If a client's server does not respond within **10 seconds** to a postback/pingback request, the connection will time out, and the task will be moved to the "Tasks Ready" list.
* **Billing Details:** Accounts are billed for every 20 questions retrieved. Individual tasks with high priority (`priority: 2`) incur additional charges.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task get](task_get.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
