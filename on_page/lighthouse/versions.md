---
type: Concept
title: On page - Lighthouse - Versions
description: Documentation for On page - Lighthouse - Versions
resource: https://docs.dataforseo.com/v3/on_page/lighthouse/versions
tags: [on_page, lighthouse, versions]
timestamp: 2026-07-05T18:51:26.213Z
---
<!-- AUTO:breadcrumbs -->
Up: [lighthouse overview](overview.md) · [on page overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### OnPage Lighthouse API Versions

This endpoint retrieves a list of available Google Lighthouse integration versions supported by the DataForSEO OnPage API. Making a request to this endpoint is free of charge and helps you identify which specific Lighthouse version string to pass in your subsequent OnPage Lighthouse tasks.

---

### Endpoint Information
* **HTTP Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/on_page/lighthouse/versions`
* **Authorization:** Basic Auth (using your DataForSEO credentials)
* **Content-Type:** `application/json`

---

### Constraints & Important Behavior
* **Cost:** Free (your account is not charged for querying this endpoint).
* **Versioning:** Returning a version with `"default": false` requires manual specification in the `version` field of your Task POST request if you wish to use it.

---

### Key Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `tasks.id` | string | Unique task identifier in UUID format. |
| `tasks.status_code` | integer | Status code of the task (e.g., `20000` for success). |
| `tasks.result` | array | Contains an array of available versions. |
| `tasks.result.available_versions` | array | List of supported Lighthouse versions and their defaults. |
| `tasks.result.available_versions.version` | string | The specific Google Lighthouse engine version available. |
| `tasks.result.available_versions.default` | boolean | Indicates if this version is the fallback default when no version is specified. |
