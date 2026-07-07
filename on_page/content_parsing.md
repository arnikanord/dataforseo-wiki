---
type: Concept
title: On page - Content parsing
description: Documentation for On page - Content parsing
resource: https://docs.dataforseo.com/v3/on_page/content_parsing
tags: [on_page, content_parsing]
timestamp: 2026-07-05T18:50:16.712Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint parses the content of a specified web page and returns its structured layout, including headings, anchors, link URLs, and textual content. It allows developers to extract precise primary, secondary, and tabular data, with an option to retrieve the page content formatted in Markdown.

### HTTP Request
`POST https://api.dataforseo.com/v3/on_page/content_parsing`

### Key Constraints
* **Prerequisite**: To use this endpoint, the `enable_content_parsing` parameter in the initial [Task Post request](https://docs.dataforseo.com/v3/on_page-task_post/) must be set to `true`.
* **JSON Format**: All POST payload data must be formatted in JSON with UTF-8 encoding.
* **Data Retention**: Task results can be retrieved for free within 30 days of creation.

### Request Parameters

| Field Name | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `url` | string | **Yes** | The URL of the target page you want to parse. |
| `id` | string | **Yes** | The unique ID of the task, retrieved from the response of the Task POST endpoint. |
| `markdown_view` | boolean | No | Optional. If set to `true`, the response will include a `page_as_markdown` field containing the Markdown-formatted content. Default is `false`. |
