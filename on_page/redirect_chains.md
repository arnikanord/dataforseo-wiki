---
type: Concept
title: On page - Redirect chains
description: Documentation for On page - Redirect chains
resource: https://docs.dataforseo.com/v3/on_page/redirect_chains
tags: [on_page, redirect_chains]
timestamp: 2026-07-05T18:48:25.605Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Redirect Chains endpoint allows users to retrieve and trace a complete sequence of redirects or redirect loops identified during an on-page crawl session. By sending the crawl task ID, developers can easily diagnose multiple redirect paths and pinpoint broken URLs or loop configurations.

### HTTP Method & Endpoint
`POST  https://api.dataforseo.com/v3/on_page/redirect_chains`

### Key Request Parameters

| Field Name | Type | Constraint | Description |
| :--- | :--- | :--- | :--- |
| `id` | string | **Required** | The unique task ID generated in the initial On-Page Task POST response. |
| `url` | string | Optional | Target absolute URL to filter and return only chains containing that specific address. |
| `limit` | integer | Optional | Max number of chains returned. Default: `100`, Max: `1000`. |
| `offset` | integer | Optional | Offset position in the results array. Default: `0`, Max: `2000000`. |
| `filters` | array | Optional | Supports exactly **one** filter parameter: `is_redirect_loop`. Valid operators: `regex`, `not_regex`, `=`, `<>`. Example: `["is_redirect_loop", "=", "true"]`. |
| `tag` | string | Optional | User-defined tag for request identification. Max: 255 characters. |
