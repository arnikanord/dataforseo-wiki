---
type: Concept
title: On page - Lighthouse - Audits
description: Documentation for On page - Lighthouse - Audits
resource: https://docs.dataforseo.com/v3/on_page/lighthouse/audits
tags: [on_page, lighthouse, audits]
timestamp: 2026-07-05T18:51:15.307Z
---
<!-- AUTO:breadcrumbs -->
Up: [lighthouse overview](overview.md) · [on page overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### OnPage Lighthouse API Audits Endpoint

The OnPage Lighthouse API endpoint retrieves the complete list of available audit titles generated from Google’s open-source Lighthouse project. You can use these returned titles to configure and fetch specific website quality test results when making subsequent Task POST requests.

#### Connection Information

*   **HTTP Method:** `GET`
*   **Endpoint:** `https://api.dataforseo.com/v3/on_page/lighthouse/audits`
*   **Authentication:** Basic Auth (using credentials from the DataForSEO dashboard)
*   **Headers:** `Content-Type: application/json`

#### Important Response Parameters & Constraints

*   **`audits`** (array): The collection of available Lighthouse audit titles found under the path `tasks[].result[].audits`.
    *   *Constraint:* Audit titles can change dynamically depending on whether a test passes or fails, and they may format results using Markdown. 
    *   *Constraint:* If an audit title contains a forward slash (`/`), you must perform searches using only the final word following the slash.
*   **`status_code`** (integer): Represents the current status of the API request (commonly `20000` for success).
*   **Pricing Constraint:** Running a `GET` request on this endpoint contains a cost of **$0.00** (your account will not be charged).
