---
type: Concept
title: Backlinks - Bulk new lost backlinks - Live
description: Documentation for Backlinks - Bulk new lost backlinks - Live
resource: https://docs.dataforseo.com/v3/backlinks/bulk_new_lost_backlinks/live
tags: [backlinks, bulk_new_lost_backlinks, live]
timestamp: 2026-07-05T18:57:40.604Z
---
<!-- AUTO:breadcrumbs -->
Up: [backlinks overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Bulk New & Lost Backlinks API

This endpoint retrieves the quantity of new and lost backlinks for up to 1,000 specified domains, subdomains, and webpages. It tracks link status changes compared to a defined threshold date using historical data spanning the last 365 days.

#### Endpoint
- **Method:** `POST`
- **URL:** `https://api.dataforseo.com/v3/backlinks/bulk_new_lost_backlinks/live`
- **Content-Type:** `application/json` (UTF-8)

#### Key Request Parameters
- **`targets`** (*array of strings*, **Required**): An array containing up to 1,000 domains, subdomains, or exact webpage URLs to analyze. Domains must exclude `https://` and `www.`, whereas exact webpages must use absolute URLs.
- **`date_from`** (*string*, Optional): The baseline date (`"yyyy-mm-dd"`) used to determine if a backlink is "new" (appeared after this date) or "lost" (not found after this date, but present before). The minimum allowable date is exactly one year prior to today's date, and the default is one month prior to today's date.
- **`tag`** (*string*, Optional): A custom identifier string (up to 255 characters) returned in the response to help match tasks with results.

#### Constraints & Limits
- **Bulk Limit:** Maximum of 1,000 target entries per request payload.
- **Rate Limit:** Up to 2,000 API calls per minute; maximum of 30 simultaneous requests.
- **Historical Limit:** Maximum lookup depth for `date_from` is 365 days in the past.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
