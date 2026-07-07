---
type: Concept
title: On page - Raw html
description: Documentation for On page - Raw html
resource: https://docs.dataforseo.com/v3/on_page/raw_html
tags: [on_page, raw_html]
timestamp: 2026-07-05T18:49:46.214Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### OnPage API Raw HTML

This API endpoint retrieves the full raw HTML of a specified page from an existing OnPage crawl task. It allows you to access cached web page content gathered during crawl sessions for up to 7 days for free.

#### Request Parameters

| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `id` | string | **Yes** | The unique ID of the OnPage task, obtained in the response of the Task POST endpoint. |
| `url` | string | **Conditional** | The absolute URL of the page to request raw HTML. This field is optional only if the task was created using the Instant Pages endpoint. |

#### Constraints and Requirements

- **Prerequisite:** To use this endpoint, the `store_raw_html` parameter must be explicitly configured to `true` in the initial [Task Post](https://docs.dataforseo.com/v3/on_page/task_post/) request.
- **Payload Format:** All request data must be formatted in a JSON array and sent via the HTTP `POST` method with UTF-8 encoding.
