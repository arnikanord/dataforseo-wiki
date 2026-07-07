---
type: Concept
title: Databases - Google play - Listings
description: Documentation for Databases - Google play - Listings
resource: https://docs.dataforseo.com/v3/databases/google_play/listings
tags: [databases, google_play, listings]
timestamp: 2026-07-05T19:34:56.015Z
---
<!-- AUTO:breadcrumbs -->
Up: [databases overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Play Listings Database offers structured data on over a million Android applications published on Google Play. It provides comprehensive application profiles, including developers' details, ratings, install counts, pricing information, and similar application recommendations.

---

### Important Constraints
- **Location Limitations**: Data is currently restricted and available only for the **United States** (location code `2840`).
- **Format Requirements**: The database is available exclusively in **JSON format**. 
- **Language Code**: Requires a valid language code associated with the location (e.g., `en` for English).

---

### Key Schema Parameters

| Parameter | Type | Description / Constraints |
| :--- | :--- | :--- |
| `app_id` | string | Unique application identifier (e.g., `com.gg.smashtheplanet`). |
| `location_code` | string | Country identifier. **Must be set to `2840`** (United States). |
| `language` | string | Language identifier (e.g., `en`). |
| `installs_count` | integer | The exact numeric count of app downloads. |
| `released_date` | string | UTC release date formatted as `yyyy-mm-dd hh-mm-ss +00:00`. |
| `price` | object | Contains currency, current price (`current`), and `is_free` boolean status. |
| `rating` | object | Rating details (limits: `rating_type` restricts to `Max5`, max value of `5`). |
