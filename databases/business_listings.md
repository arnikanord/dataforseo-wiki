---
type: Concept
title: Databases - Business listings
description: Documentation for Databases - Business listings
resource: https://docs.dataforseo.com/v3/databases/business_listings
tags: [databases, business_listings]
timestamp: 2026-07-05T19:36:06.713Z
---
<!-- AUTO:breadcrumbs -->
Up: [databases overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Business Listings Database

The Business Listings Database provides access to millions of point-of-interest (POI) records containing public details of business entities compiled from Google Maps. Available in JSON and CSV formats, each record includes rich data profiles containing categories, contact information, coordinate mapping, reviews, and operating hour details.

### Important Parameters

* **`cid`** (string): The Google-defined unique client ID of a local establishment, essential for mapping and querying reviews.
* **`place_id`** (string): A unique Google-defined place identifier used to reference a specific local establishment.
* **`category_ids`** (array): Global, static category identifiers that remain consistent regardless of the target country.
* **`latitude` / `longitude`** (float): Precise geographic coordinates used to plot the POI in location-based applications.
* **`work_hours`** (object): Real-time scheduling details including current operational statuses (`open`, `close`, `temporarily_closed`, `closed_forever`).
* **`popular_times`** (object): Historical occupancy markers indicating busy hours using a localized popularity index scale (`0` to `100`).
* **`contacts`** (array): Details the types (`type`), values (`value`), and origin traces (`source`) of available business contact channels.

### Constraints & Formats

* **Structure Format:** Data outputs conform strictly to either CSV flat files or deeply nested JSON schemas.
* **Dates & Timestamps:** Timestamps must follow specific standards. The `time_update` field adheres to **ISO 8601** format (`YYYY-MM-DDThh:mm:ss`), whereas `first_seen` uses **UTC** format (`yyyy-mm-dd hh-mm-ss +00:00`).
* **Authentication Constraint:** API access requires the extraction of your personal API credentials (integrated as authentication header secrets) from the DataForSEO dashboard database console instead of standard accounts logins.
