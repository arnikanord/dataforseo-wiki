---
type: Concept
title: Databases - App store - Listings
description: Documentation for Databases - App store - Listings
resource: https://docs.dataforseo.com/v3/databases/app_store/listings
tags: [databases, app_store, listings]
timestamp: 2026-07-05T19:35:25.717Z
---
<!-- AUTO:breadcrumbs -->
Up: [databases overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

The App Store Listings Database provides comprehensive details on over a million iOS applications published on the Apple App Store, including metadata, user ratings, and pricing. It is delivered exclusively in JSON format and contains detailed listings covering features like version history, developer details, similar apps, and content advisories.

### Key Constraints

*   **Format Limitation:** Available in JSON format only.
*   **Geographic Restriction:** Data is currently limited only to the `United States` (location code `2840`).

### Important Parameters

#### Request/Root Level Parameters
*   **`app_id`** (string, Required): The unique identifier of the target application.
*   **`location`** (integer, Required): Location code for the query (must be `2840` for US).
*   **`language`** (string, Required): Code of the target language (e.g., `en`).

#### Key Application Metadata (`item` array)
*   **`main_category`** (string): The primary genre or category of the app.
*   **`price`** (object): Price details including `current` (float), `currency` (string), and `is_free` (boolean).
*   **`rating`** (object): App review rating details including `value` (float) and `rating_max` (integer).
*   **`similar_apps`** (array): List of similar applications including their `app_id`, `title`, and `url`.
*   **`more_apps_by_developer`** (array): List of other apps published by the same developer.
