---
type: Concept
title: Backlinks - Index
description: Documentation for Backlinks - Index
resource: https://docs.dataforseo.com/v3/backlinks/index
tags: [backlinks, index]
timestamp: 2026-07-05T18:53:05.711Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

# Backlinks Index API

This endpoint provides the total number of backlinks, domains, and pages current in the database at the time of the request. It also delivers index volume stats and history for the last 12 months.

## API Endpoint
* **HTTP Method:** `GET`
* **URL:** `https://api.dataforseo.com/v3/backlinks/index`

## Constraints & Rules
* **Authentication:** Requires Basic Authentication using your DataForSEO credentials (converted to Base64). 
* **Pricing:** Using this specific index API does not charge your account balance.
* **Temporal Limit:** Monthly history metrics within the `index_history` array are strictly available starting from `2021-10-01` in the UTC format (`yyyy-mm-dd`).

## Important Response Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `result.total_backlinks` | Integer | Total number of backlinks in the database at the moment of request execution. |
| `result.total_pages` | Integer | Total number of pages indexed in the database at the moment of request execution. |
| `result.total_domains` | Integer | Total number of domains indexed in the database at the moment of request execution. |
| `result.index_history` | Array | Monthly volume metadata containing historical database size for the past 12 months. |
| `result.index_history[].date` | String | Specific UTC date (`yyyy-mm-dd`) referencing the historical record. |
