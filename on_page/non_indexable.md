---
type: Concept
title: On page - Non indexable
description: Documentation for On page - Non indexable
resource: https://docs.dataforseo.com/v3/on_page/non_indexable
tags: [on_page, non_indexable]
timestamp: 2026-07-05T18:48:40.529Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### OnPage API Non-indexable Pages

This endpoint retrieves a list of website pages blocked from being indexed by search engines due to `robots.txt`, meta tags, HTTP headers, or excessive redirects. It is a cost-free POST request that allows you to review blocked resources within 30 days of setting the crawl task.

#### Endpoint
* **Method:** `POST`
* **URL:** `https://api.dataforseo.com/v3/on_page/non_indexable`

#### Key Request Parameters

| Parameter | Type | Required | Description & Constraints |
| :--- | :--- | :--- | :--- |
| `id` | string | **Yes** | The unique task ID obtained from the OnPage Task POST endpoint. |
| `limit` | integer | No | Maximum number of pages to return. Default: `100`, Max: `1000`. |
| `offset` | integer | No | Number of offset pages in the results. Default: `0`, Max: `2000000`. |
| `filters` | array | No | Rules to filter results (maximum 8 filters). Supports logical operators (`and`, `or`) and comparison operators (e.g., `regex`, `=`, `like`). |

#### Important Constraints
* The body of the request must be a valid JSON array of objects.
* Filters targeting the `reason` field only accept specific values: `robots_txt`, `meta_tag`, `http_header`, `attribute`, or `too_many_redirects`.
