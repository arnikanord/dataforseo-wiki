---
type: Concept
title: Dataforseo labs - App store - Overview
description: Documentation for Dataforseo labs - App store - Overview
resource: https://docs.dataforseo.com/v3/dataforseo_labs/app_store/overview
tags: [dataforseo_labs, app_store, overview]
timestamp: 2026-07-05T18:42:11.315Z
---
<!-- AUTO:breadcrumbs -->
Up: [dataforseo labs overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The App Store endpoints in the DataForSEO Labs API provide comprehensive keyword, ranking metrics, and SERP data for mobile applications published on the Apple App Store. Utilizing a real-time "Live" retrieval method, this API allows users to identify competing apps, discover organic ranking keywords, compare keyword intersections for up to 20 apps, and retrieve bulk metrics for up to 1,000 apps simultaneously.

### Important Parameters
* **App Identifier/Target App** (specified in POST array) – The unique target App Store application used to fetch competitor, intersection, and keyword data.
* **Bulk Limits** – Up to 1,000 application identifiers can be queried at once for bulk metrics, and up to 20 applications can be compared for keyword intersections.

### Constraints
* **Retrieval Method** – Only the "Live" method is supported, which returns immediate results without separate POST and GET queues.
* **Rate Limits** – Users are restricted to a maximum of 2,000 API calls per minute (increases can be requested).

<!-- AUTO:child-links -->
## Pages in this section

_No child pages recorded._
<!-- /AUTO:child-links -->
