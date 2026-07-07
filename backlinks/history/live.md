---
type: Concept
title: Backlinks - History - Live
description: Documentation for Backlinks - History - Live
resource: https://docs.dataforseo.com/v3/backlinks/history/live
tags: [backlinks, history, live]
timestamp: 2026-07-05T18:53:45.711Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Backlinks History API

This endpoint provides aggregated, month-by-month historical backlink statistics for a specified domain dating back to January 1, 2019. It delivers essential metrics including total backlinks, new and lost referring domains, rank historical data, and granular crawling insights within a requested date range.

#### Important Constraints & Specifications
*   **Rate Limits:** Up to 2,000 API calls per minute.
*   **Temporal Limits:** Historical data is strictly limited to a minimum starting date of `2019-01-01`.
*   **Format Constraints:** The `target` domain must be provided without `https://` or `www.` (e.g., `cnn.com`).
*   **Data Availability:** Specific historical deltas, such as `new_backlinks` and `lost_backlinks`, are only populated for date ranges starting from **May 2021** forward; prior dates default to `0`.

#### Key Request Parameters

| Parameter | Type | Required | Default | Details / Constraints |
| :--- | :--- | :--- | :--- | :--- |
| `target` | string | **Yes** | — | Target domain (e.g., `cnn.com`). |
| `date_from` | string | No | `2019-01-01` | Start date in `"yyyy-mm-dd"` format (Minimum: `2019-01-01`). |
| `date_to` | string | No | Current Date | End date in `"yyyy-mm-dd"` format. |
| `rank_scale` | string | No | `one_thousand` | Scale for rank values. Supported: `one_hundred` (0-100) or `one_thousand` (0-1000). |
| `tag` | string | No | — | Custom identifier for the task (Max 255 characters). |

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
