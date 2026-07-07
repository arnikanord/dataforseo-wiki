---
type: Concept
title: Merchant - Google - Languages
description: Documentation for Merchant - Google - Languages
resource: https://docs.dataforseo.com/v3/merchant/google/languages
tags: [merchant, google, languages]
timestamp: 2026-07-05T19:06:06.735Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](overview.md) · [merchant overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

# Google Shopping Languages API

This API endpoints allows you to retrieve a complete list of supported Google Shopping languages. It returns JSON-formatted data matching language names to their corresponding ISO 639-1 standard codes.

## Endpoint Information
- **Method:** `GET`
- **URL:** `https://api.dataforseo.com/v3/merchant/google/languages`
- **Cost:** Free (your account will not be charged)

## Key Constraints
- **Authentication:** Requires Basic Authentication using your DataForSEO credentials (`login` and `password`).
- **Headers:** Code requests must include `Content-Type: application/json`.

## Key Response Fields

| Field Name | Type | Description |
| :--- | :--- | :--- |
| `tasks.result.language_name` | string | The full standard name of the supported language. |
| `tasks.result.language_code` | string | Two-letter language code compliant with the **ISO 639-1** standard. |
