---
type: Concept
title: Serp - Seznam - Languages
description: Documentation for Serp - Seznam - Languages
resource: https://docs.dataforseo.com/v3/serp/seznam/languages
tags: [serp, seznam, languages]
timestamp: 2026-07-05T17:53:55.716Z
---
<!-- AUTO:breadcrumbs -->
Up: [seznam overview](overview.md) · [serp overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Seznam Languages API

This API endpoint retrieves the list of supported languages for the Seznam search engine to assist in configuring SERP requests. There are no fees associated with calling this endpoint, and it returns JSON-formatted data containing the task details and results.

---

### Endpoint Information
- **HTTP Method:** `GET`
- **URL:** `https://api.dataforseo.com/v3/serp/seznam/languages`
- **Authentication:** Basic Auth (using your DataForSEO credentials)

---

### Key Constraints & Details
- **Engine Limitation:** The Seznam search engine supports the **Czech (cs)** language only.
- **Pricing:** Free of charge (your account balance will not be billed).

---

### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks` | Array | Contains information specific to the API request and task execution. |
| `tasks[].result` | Array | List of returned language objects. |
| `tasks[].result[].language_name` | String | The full name of the supported language (e.g., `"Czech"`). |
| `tasks[].result[].language_code` | String | The ISO 639-1 code for the language (e.g., `"cs"`). |
