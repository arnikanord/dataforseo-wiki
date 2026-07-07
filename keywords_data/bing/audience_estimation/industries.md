---
type: Concept
title: Keywords data - Bing - Audience estimation - Industries
description: Documentation for Keywords data - Bing - Audience estimation - Industries
resource: https://docs.dataforseo.com/v3/keywords_data/bing/audience_estimation/industries
tags: [keywords_data, bing, audience_estimation, industries]
timestamp: 2026-07-05T18:22:15.612Z
---
<!-- AUTO:breadcrumbs -->
Up: [bing overview](../overview.md) · [keywords data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API retrieves the list of supported industries used by the Bing Ads Audience Estimation endpoint. It returns essential mapping details, pairing industry names with their corresponding unique IDs, to help you configure targeted audience estimation tasks.

### API Endpoint
*   **HTTP Method:** `GET`
*   **URL:** `https://api.dataforseo.com/v3/keywords_data/bing/audience_estimation/industries`

### Key Request Constraints
*   **Authentication:** Requires Basic Authentication using your DataForSEO credentials (`login` and `password` encoded in Base64).
*   **Headers:** Must include `'Content-Type: application/json'`.
*   **No Payload:** This endpoint does not require any request body parameters, as it is a standard GET request.

### Crucial Response parameters
*   **`tasks`** *(array)*: Contains the array of executed tasks.
    *   **`result`** *(array)*: Holds the resulting data payload.
        *   **`industry_id`** *(integer)*: The unique identifier for the industry.
        *   **`industry_name`** *(string)*: The name of the industry.
*   **`status_code`** *(integer)*: Standard DataForSEO API execution code (success is indicated by `20000`).
