---
type: Concept
title: Dataforseo labs - Status
description: Documentation for Dataforseo labs - Status
resource: https://docs.dataforseo.com/v3/dataforseo_labs/status
tags: [dataforseo_labs, status]
timestamp: 2026-07-05T18:32:26.926Z
---
<!-- AUTO:breadcrumbs -->
Up: [dataforseo labs overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

This endpoint retrieves the last update status and dates for the Google, Bing, and Amazon datasets within the DataForSEO Labs API. It allows integrators to verify the freshness of the index and is completely free to call.

---

### API Endpoint

* **HTTP Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/dataforseo_labs/status`
* **Authentication:** HTTP Basic Auth (using your DataForSEO credentials).

---

### Important Response Parameters

* **`status_code`** *(integer)*: System status code verifying success (typically `20000`).
* **`tasks.result`** *(array)*: Contains platform-specific update information:
  * **`google.date_update`** *(string)*: Last update date for Google endpoints (e.g., `2022-05-16`).
  * **`bing.date_update`** *(string)*: Last update date for Bing endpoints (e.g., `2022-05-16`).
  * **`amazon.date_update`** *(string)*: Last update date for Amazon endpoints (e.g., `2022-05-23`).

---

### Key Constraints

* **Zero Cost:** Running this API task has a cost of `0.00 USD` (no charges are applied to your account balance).
* **Return Format:** Results are always returned in a standard JSON-encoded `tasks` array.
