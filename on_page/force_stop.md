---
type: Concept
title: On page - Force stop
description: Documentation for On page - Force stop
resource: https://docs.dataforseo.com/v3/on_page/force_stop
tags: [on_page, force_stop]
timestamp: 2026-07-05T18:45:57.317Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

# OnPage API Force Stop

This API endpoint is designed to immediately halt the active crawl process of websites associated with specified task IDs. Halting the crawl does not delete your data; you can still access and download all website pages scanned up to the point of cancellation for up to 30 days.

### Endpoint Information
* **HTTP Method:** `POST`
* **URL:** `https://api.dataforseo.com/v3/on_page/force_stop`
* **Content-Type:** `application/json` (UTF-8)

### Important Parameters & Constraints

* **`id`** *(string, required)*: The unique identifier (UUID) of the task you wish to stop, which is obtained from the response of the Task POST endpoint.
* **Batch Limit**: You can specify up to **1,000** task `id` values as separate objects within the POST request array.
* **Pricing**: There is no charge for invoking this function.
