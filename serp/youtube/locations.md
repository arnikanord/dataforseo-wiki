---
type: Concept
title: Serp - Youtube - Locations
description: Documentation for Serp - Youtube - Locations
resource: https://docs.dataforseo.com/v3/serp/youtube/locations
tags: [serp, youtube, locations]
timestamp: 2026-07-05T17:43:15.919Z
---
<!-- AUTO:breadcrumbs -->
Up: [youtube overview](overview.md) · [serp overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### SERP YouTube Locations List API

This API allows you to retrieve a comprehensive list of supported geographic locations for setting up YouTube SERP tasks. Users can optionally filter this list of locations by country to streamline their integration workflow.

---

### API Endpoints

* **Get All Locations:** `GET https://api.dataforseo.com/v3/serp/youtube/locations`
* **Get Locations by Country:** `GET https://api.dataforseo.com/v3/serp/youtube/locations/$country`

---

### Request Parameters

| Parameter | Type | Required/Optional | Description |
| :--- | :--- | :--- | :--- |
| `country` | string | Optional | A 2-letter ISO country code (e.g., `us`) appended to the path or sent in the URL to filter the list of locations. |

---

### Key Response Fields

| Field Name | Type | Description |
| :--- | :--- | :--- |
| `tasks.result.location_code` | integer | Unique location identifier. |
| `tasks.result.location_name` | string | Full name of the geographic location. |
| `tasks.result.location_code_parent` | integer | The identifier of the parent/superordinate geographic location. |
| `tasks.result.country_iso_code` | string | ISO country code representing the location. |
| `tasks.result.location_type` | string | Geographic classification of the location (e.g., `Country`, `State`). |

---

### Constraints

* All locations within **Russia** and **Belarus** are unsupported and unavailable across this and all other DataForSEO services.
